"""Write patristic distances from a cell-labelled SiFit tree in input-cell order."""
import csv
from math import fsum
import sys
from Bio import Phylo
from pathlib import Path

tree = Phylo.read(sys.argv[1], 'newick')
cells = Path(sys.argv[2]).read_text().split()
paths = {tip.name: {node: node.branch_length or 0 for node in tree.get_path(tip)}
         for tip in tree.get_terminals()}
assert len(tree.get_terminals()) == len(cells) and set(paths) == set(cells)
writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
writer.writerow(['cell', *cells])
for a in cells:
    values = []
    for b in cells:
        edges = paths[a].keys() ^ paths[b].keys()
        values.append(fsum(paths[a].get(edge, paths[b].get(edge, 0)) for edge in edges))
    writer.writerow([a, *values])
