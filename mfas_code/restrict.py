"""Restrict a connectome to a named subset of cells.

usage: python3 -I restrict.py graph.csv ann.tsv keep.txt out_graph.csv out_ann.tsv

`ann.tsv` maps the graph's integer node ids to cell names (columns
"index" then "name"); `keep.txt` lists cell names, one per line, in the
*normalised* form this script produces. A connection survives only if both
endpoints survive. Node ids are renumbered from zero.

**Names are normalised before matching.** The same cell is written `AS1` in
the OpenWorm copy of White et al. 1986 and `AS01` by Cook et al. 2019, so a
naive string match silently loses 50 of 297 cells and invents a coverage
difference that is not there. Normalisation upper-cases and strips leading
zeros from an embedded number: `AS01` -> `AS1`, `DA01` -> `DA1`.

This exists for one purpose: comparing two reconstructions, or two sexes,
on the cells they actually share. Restricting changes the denominator, so a
restricted graph's recurrence is only comparable with another restricted
graph built the same way -- never with a whole-animal figure.

Pure stdlib.
"""
import csv
import re
import sys


def norm(n):
    m = re.fullmatch(r"([A-Za-z]+)0*(\d+)([A-Za-z]*)", n.strip())
    if m:
        return m.group(1).upper() + str(int(m.group(2))) + m.group(3).upper()
    return n.strip().upper()


graph_in, ann_in, keep_in, graph_out, ann_out = sys.argv[1:6]

name_of = {}
with open(ann_in, newline="") as f:
    r = csv.reader(f, delimiter="\t")
    next(r)
    for row in r:
        if len(row) >= 2 and row[1].strip():
            name_of[row[0].strip()] = norm(row[1])

keep = set()
with open(keep_in) as f:
    for line in f:
        if line.strip():
            keep.add(norm(line))

survivors = {i for i, nm in name_of.items() if nm in keep}

rows = []
nodes = {}
tot_in = tot_out = n_in = 0
with open(graph_in, newline="") as f:
    r = csv.reader(f)
    next(r)
    for a, b, w in r:
        w = int(w)
        tot_in += w
        n_in += 1
        if a not in survivors or b not in survivors:
            continue
        for x in (a, b):
            if x not in nodes:
                nodes[x] = len(nodes)
        rows.append((nodes[a], nodes[b], w))
        tot_out += w

with open(graph_out, "w", newline="") as f:
    w_ = csv.writer(f)
    w_.writerow(["Source Node  ID", "Target Node ID", "Edge Weight"])
    for a, b, w in sorted(rows):
        w_.writerow([a, b, w])

with open(ann_out, "w", newline="") as f:
    w_ = csv.writer(f, delimiter="\t")
    w_.writerow(["index", "name"])
    for old, new in sorted(nodes.items(), key=lambda kv: kv[1]):
        w_.writerow([new, name_of[old]])

print(f"  cells in annotation ..... {len(name_of):,}")
print(f"  names requested ......... {len(keep):,}")
print(f"  cells kept .............. {len(nodes):,}")
print(f"  connections {n_in:,} -> {len(rows):,}")
print(f"  weight      {tot_in:,} -> {tot_out:,}")
