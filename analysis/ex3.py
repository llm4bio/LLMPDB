"""Recalculate the Ex3 antigen spacing table from the six deposited mmCIFs.

Run from a checkout of LLMPDB with Gemmi installed:
    python3 analysis/ex3.py > ex3.csv
To analyze another copy, provide its 48_Ex3 directory as the only argument.
"""
import csv
import math
from pathlib import Path
import sys

import gemmi


# Domain order and conformation are annotations from _struct.title, not inferred
# from the measured distances. Chain B (the diabody) is deliberately excluded.
PAIRS = [('closed', '9IP8', '9IPC'), ('middle', '9IP9', '9IPD'), ('open', '9IPA', '9IPE')]


def landmarks(path, order, conformation):
    block = gemmi.cif.read_file(str(path)).sole_block()
    title = block.find_value('_struct.title')
    if f'{order}-type' not in title or f'{conformation} conformation' not in title:
        raise ValueError(f'Unexpected domain order or conformation in {path}')
    table = block.find('_atom_site.', [
        'label_asym_id', 'label_seq_id', 'label_comp_id', 'label_atom_id',
        'Cartn_x', 'Cartn_y', 'Cartn_z', 'pdbx_PDB_model_num',
    ])
    coords = {}
    for chain, seq, residue, atom, x, y, z, model in table:
        if chain not in {'A', 'C'} or atom != 'CA' or model != '1':
            continue
        key = (chain, int(seq), residue)
        if key in coords:
            raise ValueError(f'Ambiguous site {key} in {path}')
        coords[key] = (float(x), float(y), float(z))
    return coords


def spacing(coords, keys):
    # Unweighted, intra-deposition Euclidean distance between the two centroids.
    centers = []
    for chain in ('A', 'C'):
        points = [coords[k] for k in keys if k[0] == chain]
        centers.append([math.fsum(axis) / len(points) for axis in zip(*points)])
    return math.dist(*centers)


def main(directory):
    models = {}
    for state, hl, lh in PAIRS:
        for order, code in [('HL', hl), ('LH', lh)]:
            models[code] = landmarks(directory / f'48_Ex3_{code}.cif', order, state)
    common = sorted(set.intersection(*(set(model) for model in models.values())))
    counts = [sum(key[0] == chain for key in common) for chain in ('A', 'C')]
    if counts != [508, 168]:
        raise ValueError(f'Unexpected numbers of shared sEGFR/CD3 sites: {counts}')
    writer = csv.writer(sys.stdout, lineterminator=chr(10))
    writer.writerow(['state', 'HL_PDB', 'LH_PDB', 'sEGFR_shared_CA', 'CD3_shared_CA',
                     'HL_A', 'LH_A', 'LH_minus_HL_A', 'HL_all_resolved_A', 'LH_all_resolved_A'])
    for state, hl, lh in PAIRS:
        a, b = [spacing(models[code], common) for code in (hl, lh)]
        all_sites = [spacing(models[code], models[code]) for code in (hl, lh)]
        distances = [f'{x:.4f}' for x in (a, b, b-a, *all_sites)]
        writer.writerow([state, hl, lh, *counts, *distances])


if __name__ == '__main__':
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path('Relaxed/48_Ex3'))
