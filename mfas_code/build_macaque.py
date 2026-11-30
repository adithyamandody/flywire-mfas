"""Build an MFAS graph from the macaque interareal connectivity of
Markov et al. (2014).

usage: python3 -I build_macaque.py FLN_rawdata.csv out_graph.csv out_ann.tsv

The data comes from retrograde tracer injections: a tracer is placed in one
area and travels backwards along axons, so neurons that project INTO the
injected area become labelled. The injected area is therefore the **target**
and the areas holding labelled neurons are the **sources**.

Getting that backwards would inverted the whole hierarchy, so it is checked
rather than assumed: the injected column holds 29 distinct areas (Markov
injected 29 of 91) and its FLN values sum to 1.000 per area, which is what
a fraction-of-labelled-neurons measure must do per injection.

Only the **29 x 29 edge-complete subgraph** is used. Connections into the
other 62 areas were never measured, so including them would mean treating
"not injected" as "no connection".

Weight is FLN, the fraction of labelled neurons, averaged over repeat
injections of the same target in different animals and then scaled to
integers because the solver works in integers. FLN spans five orders of
magnitude, so the scale is chosen to keep the smallest connection non-zero.

Pure stdlib.
"""
import csv
import sys

src_path, out_graph, out_ann = sys.argv[1], sys.argv[2], sys.argv[3]
SCALE = 10 ** 7

rows = []
with open(src_path, encoding="utf-8", errors="replace") as f:
    for r in csv.reader(f, delimiter="\t"):
        if not r or r[0].lstrip().startswith("#") or not r[0].strip():
            continue
        if len(r) < 6:
            continue
        rows.append(r)

targets = {r[3].strip() for r in rows}
sources = {r[2].strip() for r in rows}
print(f"rows {len(rows):,} | injected/target areas {len(targets)} | "
      f"source areas {len(sources)}")

# sanity: FLN must sum to ~1 per (case, target)
per_case = {}
for r in rows:
    per_case.setdefault((r[1].strip(), r[3].strip()), 0.0)
    per_case[(r[1].strip(), r[3].strip())] += float(r[4])
bad = [k for k, v in per_case.items() if not 0.95 <= v <= 1.05]
print(f"injections whose FLN does not sum to ~1: {len(bad)} of {len(per_case)}")

core = sorted(targets)                       # the 29 edge-complete areas
idx = {a: i for i, a in enumerate(core)}

# average FLN over repeat injections of the same target
acc = {}
ncase = {}
for r in rows:
    s, t, fln = r[2].strip(), r[3].strip(), float(r[4])
    if s not in idx or t not in idx or s == t:
        continue
    acc[(s, t)] = acc.get((s, t), 0.0) + fln
    ncase.setdefault(t, set()).add(r[1].strip())
cases = {t: len(v) for t, v in ncase.items()}
edges = {}
for (s, t), v in acc.items():
    w = int(round(v / cases[t] * SCALE))
    if w > 0:
        edges[(s, t)] = w

with open(out_graph, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Source Node  ID", "Target Node ID", "Edge Weight"])
    for (s, t), v in sorted(edges.items(), key=lambda kv: (idx[kv[0][0]], idx[kv[0][1]])):
        w.writerow([idx[s], idx[t], v])

with open(out_ann, "w", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["index", "area", "injections"])
    for a in core:
        w.writerow([idx[a], a, cases.get(a, 0)])

tot = sum(edges.values())
dens = len(edges) / (len(core) * (len(core) - 1))
print(f"\n29x29 edge-complete subgraph:")
print(f"  areas            {len(core)}")
print(f"  connections      {len(edges):,}  (density {100*dens:.1f}%)")
print(f"  total weight     {tot:,}")
print(f"  smallest weight  {min(edges.values()):,}")
print(f"  largest weight   {max(edges.values()):,}")
print(f"  areas injected in more than one animal: "
      f"{sum(1 for c in cases.values() if c > 1)}")
