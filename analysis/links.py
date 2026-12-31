"""Measure selected named connections in the primary PDBs, using only Python."""

import csv
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1] / "Relaxed"
# Expected endpoint identities keep unrelated disulfides, glycans and metal contacts out.
EXAMPLES = {
    "02": ("LYS.NZ", "S18.C2", 1),
    "03": ("LYS.NZ", "MCC.C52", 4),
    "04": ("CYS.SG", "DXD.C71", 8),
    "08": ("LYS.NZ", "ASP.CG", 2),
    "19": ("OMU.O3'", "L96.P2", 1),
    "36": ("LYS.NZ", "GLY.C", 2),
    "43": ("LYS.NZ", "GLY.C", 1),
    "69": ("CYS.SG", "DCY.SG", 2),
    "70": ("LIN.S", "LIN.S", 3),
}


def endpoint(line):
    atom = line[12:16].strip()
    res = line[17:20].strip()
    label = f"{line[21]}.{res}.{line[22:27].strip()}.{atom}"
    if res == "LIN" and line[76:78].strip() == "S":
        atom = "S"
    coords = tuple(float(line[k : k + 8]) for k in (30, 38, 46))
    return f"{res}.{atom}", label, coords


def measure(path, left, right):
    atoms, bonds = {}, set()
    for line in path.read_text().splitlines():
        if line.startswith(("ATOM  ", "HETATM")):
            atoms[int(line[6:11])] = endpoint(line)
        elif line.startswith("CONECT"):
            for i in range(11, len(line.rstrip()), 5):
                bonds.add(tuple(sorted((int(line[6:11]), int(line[i : i + 5])))))
    for a, b in sorted(bonds):
        if (atoms[a][0], atoms[b][0]) == (right, left) and left != right:
            a, b = b, a
        if (atoms[a][0], atoms[b][0]) == (left, right):
            length = math.dist(atoms[a][2], atoms[b][2])
            yield path.name, a, atoms[a][1], b, atoms[b][1], f"{length:.4f}"


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["file", "serial_1", "site_1", "serial_2", "site_2", "distance_A"])
    for case, (left, right, expected) in EXAMPLES.items():
        (folder,) = ROOT.glob(case + "_*")
        primary = json.loads((folder / "case.json").read_text())["primary"]
        rows = list(measure(folder / primary, left, right))
        if len(rows) != expected:
            raise ValueError(
                f"{primary} yielded {len(rows)} links, expected {expected}"
            )
        writer.writerows(rows)


if __name__ == "__main__":
    main()
