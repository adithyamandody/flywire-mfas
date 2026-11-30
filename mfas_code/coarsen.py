"""Coarse-grain a neuron-level connectome into a region-level one.

usage: python3 -I coarsen.py graph.csv ann.tsv column out_graph.csv

Aggregates every neuron into the group named by `column` of the annotation
file, sums connection weight between groups, and drops within-group weight
(a region-level graph has no self-loops, exactly as an area-level tracer
graph has none).

This exists to test a comparison the field makes routinely: area-level
connectomes (macaque, human MRI) against neuron-level ones (fly, worm).
Aggregation creates reciprocity -- two regions that hold any neurons wired
in opposite directions become a reciprocal pair -- so measured recurrence
is not scale-free and the two cannot be compared directly. See MACAQUE.md.

Pure stdlib.
"""
import csv
import sys
from collections import Counter

graph_path, ann_path, column, out_path = sys.argv[1:5]

ann = list(csv.reader(open(ann_path), delimiter="\t"))
col = ann[0].index(column)
group = {r[0]: r[col] for r in ann[1:] if len(r) > col}

agg = Counter()
read = dropped_unannotated = dropped_within = 0
for r in list(csv.reader(open(graph_path)))[1:]:
    if len(r) < 3:
        continue
    read += 1
    a, b, w = group.get(r[0]), group.get(r[1]), int(r[2])
    if a is None or b is None:
        dropped_unannotated += w
        continue
    if a == b:
        dropped_within += w
        continue
    agg[(a, b)] += w

names = sorted({x for e in agg for x in e})
idx = {a: i for i, a in enumerate(names)}
with open(out_path, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Source Node  ID", "Target Node ID", "Edge Weight"])
    for (a, b), v in sorted(agg.items(), key=lambda kv: (idx[kv[0][0]], idx[kv[0][1]])):
        w.writerow([idx[a], idx[b], v])

tot = sum(agg.values())
dens = len(agg) / (len(names) * (len(names) - 1)) if len(names) > 1 else 0
rec = [(v, agg[(b, a)]) for (a, b), v in agg.items() if (b, a) in agg and a < b]
print(f"groups            {len(names)}")
print(f"connections       {len(agg):,}  (density {100*dens:.1f}%)")
print(f"weight kept       {tot:,}")
print(f"weight within-group, dropped   {dropped_within:,}")
print(f"weight unannotated, dropped    {dropped_unannotated:,}")
print(f"reciprocated connections       {200*len(rec)/len(agg):.1f}%")
print(f"weight in reciprocated pairs   {100*sum(x+y for x,y in rec)/tot:.1f}%")
