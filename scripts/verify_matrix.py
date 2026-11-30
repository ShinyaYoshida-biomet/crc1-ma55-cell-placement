"""Compare Leung et al. Supplemental Figure 7 to the public CRC1 input by ID."""
from collections import Counter
from pathlib import Path
import argparse
import re
import shutil

import fitz

if not __debug__:
    raise SystemExit("Run without Python optimization so all verification checks are enabled.")
DAT = Path(__file__).resolve().parents[1] / 'data' / 'raw'
parser = argparse.ArgumentParser(description=__doc__)
for name, path in [('pdf', DAT/'Leung_2017_supplement.pdf'), ('matrix', DAT/'CRC1.SiFit.input'),
                   ('cells', DAT/'CRC1_cell.labels'), ('genes', DAT/'CRC1_SNV.labels')]:
    parser.add_argument(name, nargs='?', type=Path, default=path)
parser.add_argument('--verified-matrix', type=Path)
args = parser.parse_args()
doc = fitz.open(args.pdf)
page = doc[12]
words = page.get_text('words')
cells = sorted((w[0], w[4]) for w in words
               if 180 < w[1] < 205 and re.fullmatch(r'(PDD|PA|PD|MA|MD)_\d+', w[4]))
genes = sorted((w[1], w[4]) for w in words if 65 < w[1] < 186 and 59 < w[0] and w[2] < 90)
assert len(set(name for _, name in cells)) == 178
assert len(set(name for _, name in genes)) == 16

# A false negative has observed call 0. A false positive has observed call 1.
# Both missing colors mean missing in the observed matrix.
color_to_call = {(0.82, 0.82, 0.82): 0, (0.78, 0.47, 0.64): 0,
                 (0, 0.32, 1): 1, (0.57, 0.58, 0.71): 1,
                 (1, 1, 1): 3, (0, 0, 0): 3}
tiles = []
for shape in page.get_drawings():
    rect = shape['rect']
    if shape['fill'] and 2.7 < rect.width < 2.9 and 7 < rect.height < 7.4 and 65 < rect.y0 < 188:
        rgb = tuple(round(value, 2) for value in shape['fill'])
        tiles.append((rect.y0, rect.x0, color_to_call[rgb]))
tiles.sort()
assert len(tiles) == len(cells) * len(genes)
observed = {}
for i, (_, gene) in enumerate(genes):
    row = tiles[i * len(cells):(i + 1) * len(cells)]
    assert max(y for y, _, _ in row) - min(y for y, _, _ in row) < 0.1
    for (_, cell), (_, _, call) in zip(cells, sorted(row, key=lambda tile: tile[1]), strict=True):
        observed[gene, cell] = call

names = args.cells.read_text().split()
loci = args.genes.read_text().split()
if len(names) != 178 or len(set(names)) != 178 or len(loci) != 16 or len(set(loci)) != 16:
    raise SystemExit("Expected 178 unique cell IDs and 16 unique site labels.")
reference = {}
for i, (gene, row) in enumerate(zip(loci, args.matrix.read_text().splitlines(), strict=True)):
    position, *calls = map(int, row.split())
    assert position == i
    for cell, call in zip(names, calls, strict=True):
        reference[gene, cell] = call
if observed.keys() != reference.keys():
    raise SystemExit("Cell IDs or site labels differ between the figure and matrix.")
for (gene, cell), call in observed.items():
    matrix_call = reference[gene, cell]
    if call != matrix_call:
        raise SystemExit(f"Mismatch at {cell}, {gene}: figure={call}, matrix={matrix_call}")
if args.verified_matrix:
    args.verified_matrix.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(args.matrix, args.verified_matrix)
print(f'{len(reference)} cell-site calls match by ID and gene. Counts: {dict(Counter(reference.values()))}')
for gene in loci:
    print(f'MA_55\t{gene}\t{reference[gene, "MA_55"]}')
