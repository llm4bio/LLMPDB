"""Read-only geometry audit. Run from LLMPDB with python3 analysis/audit.py."""

from pathlib import Path
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
import itertools
import json
import os
import xml.etree.ElementTree as ET
import openmm.app
import gemmi
import numpy as np
from scipy.spatial import cKDTree

ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
STANDARD = set(
    "ALA ARG ASN ASP CYS GLU GLN GLY HIS ILE LEU LYS MET PHE PRO SER THR TRP TYR VAL".split()
)
LIMITS = {"C": 4, "N": 4, "O": 2, "F": 1, "Cl": 1, "Br": 1, "I": 1, "P": 6, "S": 6}
SCOPE = {
    "units": "距离 Å，手性行列式 Å³。仅在单个 PDB 内核验，分片之间的接触未纳入。",
    "input": "检查原子序号、名称、坐标、占位率、显式 CONECT 端点和自连接。以唯一无向边计数，排除零占位、互斥 altloc、氢和虚拟珠后检查几何。",
    "representation": "beads 仅虚拟珠，trace 仅骨架点，hybrid 混合表示，atomistic 原子坐标。该分类不代表化学完整度。",
    "contacts": "重原子距离 <1.15 为极短接触。另列残基间 <1.80 的未指派接触以供复核，可能涉及缺少 CONECT 的真实键。",
    "protein": "20 种标准氨基酸可见重原子，以 Amber ff14SB 平衡键长为参照，残基内偏差 >0.15 为异常。肽键 C–N 1.15–1.60。编号跳跃且距离 >1.90 计为缺口。",
    "chirality": "L 型标准氨基酸 CA 相对 N、C、CB 及 Ile/Thr 的 CB 相对 CA、CG1/OG1、CG2 有向体积行列式须为正。",
    "disulfides": "显式 Cys SG–SG 检查 1.85–2.21。无显式连接的 1.85–2.21 SG 对另记为待核对。",
    "valence": "以可见标准氨基酸模板、标准肽键、显式非金属连接统计重原子邻居数，按互斥构象分别取上限。只筛明显过配位，未从坐标推断完整键级、质子化或配体键表。",
    "conect": "金属端点单独计数，普通显式重原子连接检查 1.15–2.30。粗粒或轨迹连接不按共价键判断。",
    "limits": "未作完整碰撞评分、密度验证、Ramachandran 或能量验证。未解析原子与非标准单体内部立体化学超出本筛查范围。",
}


def templates():
    ff = ET.parse(Path(openmm.app.__file__).parent / "data/amber14/protein.ff14SB.xml")
    ref = {
        tuple(sorted([t.get("type1"), t.get("type2")])): float(t.get("length")) * 10
        for t in ff.find("HarmonicBondForce")
    }
    result = {}
    for res in ff.find("Residues"):
        name = res.get("name")
        if name not in STANDARD | {"HIE"}:
            continue
        types = {a.get("name"): a.get("type") for a in res.findall("Atom")}
        rows = [("C", "OXT", 1.25)]
        for bond in res.findall("Bond"):
            a, b = bond.get("atomName1"), bond.get("atomName2")
            if a.startswith("H") or b.startswith("H"):
                continue
            rows.append((a, b, ref[tuple(sorted([types[a], types[b]]))]))
        result["HIS" if name == "HIE" else name] = rows
    assert set(result) == STANDARD
    return result


BONDS = templates()


def audit(path):
    structure = gemmi.read_structure(str(path))
    model = structure[0]
    raw = path.read_bytes()
    header = raw.split(b"\n", 1)[0].decode("ascii", errors="replace")
    trace = "TRACE" in header or path.stem.endswith("_3HR2")
    coarse = "BEADS ONLY" in header
    rows = []
    residues = []
    by_serial = {}
    issues = []
    counts = Counter()
    absolute = []
    chiral = []
    peptide = []
    intra = []
    disulfides = []
    explicit = set()
    extra = []
    gaps = set()
    sg = []
    seen_sites = set()

    def issue(kind, ids=(), value=None, level="error"):
        labels = []
        for i in ids:
            chain, res, a = rows[i][:3]
            alt = "." + a.altloc if a.has_altloc() else ""
            labels.append(f"{chain}/{res.name}{res.seqid}/{a.name}{alt}#{a.serial}")
        issues.append(
            dict(file=path.name, kind=kind, level=level, atoms=labels, value=value)
        )

    if len(structure) != 1 or model.count_atom_sites() == 0:
        issue("model_count", value=len(structure))
    for chain in model:
        prev = None
        for res in chain:
            rid = len(residues)
            residues.append(res)
            lookup = defaultdict(list)
            for a in res:
                j = len(rows)
                bead = coarse or (
                    len(res) == 1
                    and a.name in ("X", "B")
                    and res.name in ("PEG", "PGB", "LNK", "M6P", "LNB", "MPB", "XLK")
                )
                valid = not (bead or trace or a.is_hydrogen() or a.occ <= 0)
                rows.append((chain.name, res, a, rid, valid))
                if a.serial in by_serial or not 1 <= a.serial <= 99999:
                    issue("serial", [j], a.serial)
                by_serial[a.serial] = j
                site = (
                    chain.name,
                    res.seqid.num,
                    res.seqid.icode,
                    res.name,
                    a.name,
                    a.altloc,
                )
                if site in seen_sites or not a.name:
                    issue("atom_site", [j])
                seen_sites.add(site)
                if not 0 <= a.occ <= 1.001:
                    issue("occupancy", [j], float(a.occ))
                counts["beads"] += int(bead)
                counts["hydrogen"] += int(a.is_hydrogen())
                counts["zero_occupancy"] += int(a.occ == 0)
                if valid:
                    lookup[a.name].append(j)
                    if res.name == "CYS" and a.name == "SG":
                        sg.append(j)
            if res.name not in STANDARD or not lookup:
                prev = None
                continue
            counts["standard_residues"] += 1

            def ids(names):
                for atoms in itertools.product(*(lookup.get(key, ()) for key in names)):
                    if (
                        len(
                            {
                                rows[k][2].altloc
                                for k in atoms
                                if rows[k][2].has_altloc()
                            }
                        )
                        <= 1
                    ):
                        yield atoms

            for a, b, target in BONDS[res.name]:
                for u, v in ids((a, b)):
                    intra.append((u, v, target))
            chiral.extend(ids(("CA", "N", "C", "CB")))
            if res.name in ("ILE", "THR"):
                chiral.extend(
                    ids(("CB", "CA", "CG1" if res.name == "ILE" else "OG1", "CG2"))
                )
            if prev and "CA" in lookup and "CA" in prev[1]:
                for u, v in itertools.product(
                    prev[1].get("C", ()), lookup.get("N", ())
                ):
                    a, b = rows[u][2], rows[v][2]
                    if a.has_altloc() and b.has_altloc() and a.altloc != b.altloc:
                        continue
                    if (
                        res.seqid.num - prev[0].seqid.num > 1
                        and a.pos.dist(b.pos) > 1.90
                    ):
                        gaps.add(rid)
                    else:
                        peptide.append((u, v))
            prev = (res, lookup)
    xyz = np.array([(a.pos.x, a.pos.y, a.pos.z) for c, r, a, rid, valid in rows])
    good = np.isfinite(xyz).all(axis=1)
    for j in np.flatnonzero(~good):
        issue("nonfinite", [j])
    valid = np.array([row[4] for row in rows]) & good
    alt = np.array([ord(row[2].altloc) for row in rows])
    metal = np.array([row[2].element.is_metal for row in rows])

    def allowed(u, v):
        return valid[u] and valid[v] and (not alt[u] or not alt[v] or alt[u] == alt[v])

    for serial, neighbors in structure.conect_map.items():
        for other in neighbors:
            if serial not in by_serial or other not in by_serial or serial == other:
                issue("conect_reference", value=[serial, other])
            else:
                explicit.add(tuple(sorted([by_serial[serial], by_serial[other]])))
    for u, v in sorted(explicit):
        if not allowed(u, v):
            if valid[u] and valid[v]:
                issue("explicit_incompatible_altloc", [u, v])
            continue
        if metal[u] or metal[v]:
            counts["metal_contacts"] += 1
            continue
        extra.append((u, v))
        if (
            rows[u][2].name == rows[v][2].name == "SG"
            and rows[u][1].name == rows[v][1].name == "CYS"
        ):
            disulfides.append((u, v))
        dist = np.linalg.norm(xyz[u] - xyz[v])
        if not 1.15 <= dist <= 2.30:
            issue("explicit_length", [u, v], round(float(dist), 3))
    known = set(extra) | set(peptide)
    active = np.flatnonzero(valid)
    pairs = active[cKDTree(xyz[active]).query_pairs(1.8, output_type="ndarray")]
    u, v = pairs.T
    lengths = np.linalg.norm(xyz[u] - xyz[v], axis=1)
    compatible = (alt[u] == alt[v]) | (alt[u] == 0) | (alt[v] == 0)
    rid = np.array([row[3] for row in rows])
    for i in np.flatnonzero(compatible & (lengths < 1.15)):
        issue("short_heavy", pairs[i], round(float(lengths[i]), 3))
    for i in np.flatnonzero(
        compatible & (rid[u] != rid[v]) & (lengths >= 1.15) & ~metal[u] & ~metal[v]
    ):
        a, b = pairs[i]
        if (a, b) in known:
            continue
        aa, bb = rows[a][2], rows[b][2]
        if (
            rows[a][0] == rows[b][0]
            and rid[b] - rid[a] == 1
            and (aa.name, bb.name) in [("C", "N"), ("O3'", "P")]
        ):
            continue
        issue("unassigned_close", [a, b], round(float(lengths[i]), 3), "review")
    if sg:
        for i, j in sorted(cKDTree(xyz[sg]).query_pairs(2.21)):
            a, b = sg[i], sg[j]
            if (a, b) not in explicit and allowed(a, b):
                d = float(np.linalg.norm(xyz[a] - xyz[b]))
                issue("unassigned_ss", [a, b], round(d, 3), "review")
    if chiral:
        pts = xyz[np.array(chiral)]
        det = np.linalg.det(pts[:, 1:] - pts[:, :1])
        for j in np.flatnonzero(det <= 0):
            issue("chirality", chiral[j], round(float(det[j]), 3))
    stats = {}
    for kind, items, lo, hi in [
        ("intra", intra, None, None),
        ("peptide", peptide, 1.15, 1.60),
        ("ss", disulfides, 1.85, 2.21),
    ]:
        if not items:
            stats[kind] = {"n": 0}
            continue
        pairs = np.asarray(items)[:, :2].astype(int)
        a, b = pairs.T
        values = np.linalg.norm(xyz[a] - xyz[b], axis=1)
        stats[kind] = {
            "n": len(items),
            "min": round(float(values.min()), 3),
            "max": round(float(values.max()), 3),
        }
        if kind == "intra":
            err = abs(values - np.asarray(items)[:, 2])
            stats[kind]["max_deviation"] = round(float(err.max()), 3)
            bad = err > 0.15
        else:
            bad = (values < lo) | (values > hi)
        for j in np.flatnonzero(bad):
            issue(kind + "_length", pairs[j], round(float(values[j]), 3))
    neighbors = defaultdict(set)
    for a, b in itertools.chain(((u, v) for u, v, d in intra), peptide, extra):
        neighbors[a].add(b)
        neighbors[b].add(a)
    for a, adj in neighbors.items():
        atom = rows[a][2]
        bound = LIMITS.get(atom.element.name, 99)
        if rows[a][1].name in STANDARD:
            if atom.name in ("CA", "C") and atom.element.name == "C":
                bound = 3
            elif atom.name in ("SG", "SD"):
                bound = 2
        if len(adj) > bound:
            modes = Counter(alt[k] for k in adj if alt[k])
            degree = len(adj) - sum(modes.values()) + max(modes.values(), default=0)
            if degree > bound:
                issue("excess_degree", [a, *sorted(adj)], degree)
    representation = (
        "trace"
        if trace
        else "beads"
        if coarse
        else "hybrid"
        if counts["beads"]
        else "atomistic"
    )
    result = dict(
        representation=representation,
        archive="ARCHIVE" in header,
        atoms=len(rows),
        chains=len(model),
        heavy_checked=len(active),
        conect=len(explicit),
        gaps=len(gaps),
        chiral_centers=len(chiral),
        errors=sum(t["level"] == "error" for t in issues),
        review=sum(t["level"] == "review" for t in issues),
        by_kind=dict(Counter(t["kind"] for t in issues)),
        **counts,
        **stats,
    )
    return path.name, result, issues


def main():
    paths = sorted((ROOT / "Relaxed").glob("*/*.pdb"))
    results = {}
    issues = []
    with ProcessPoolExecutor(max_workers=min(os.cpu_count() or 1, 4)) as pool:
        for name, row, flags in pool.map(audit, paths):
            assert name not in results
            results[name] = row
            issues.extend(flags)
            if flags:
                print(name, row["by_kind"], flush=True)
    summary = {
        key: sum(row[key] for row in results.values())
        for key in [
            "atoms",
            "heavy_checked",
            "conect",
            "chiral_centers",
            "gaps",
            "errors",
            "review",
        ]
    }
    summary.update(
        files=len(results),
        representations=dict(Counter(r["representation"] for r in results.values())),
        by_kind=dict(Counter(i["kind"] for i in issues)),
    )
    print(summary)
    for name, output in [
        ("audit.json", results),
        ("audit_issues.json", dict(scope=SCOPE, summary=summary, issues=issues)),
    ]:
        path = HERE / name
        tmp = path.with_suffix(".tmp")
        tmp.write_text(
            json.dumps(output, ensure_ascii=False, indent=2, allow_nan=False)
        )
        tmp.replace(path)


if __name__ == "__main__":
    main()
