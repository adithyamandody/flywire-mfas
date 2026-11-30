"""Build an MFAS graph from a NemaNode connectivity export.

usage: python3 -I build_witvliet.py dataset.json out_graph.csv out_ann.tsv [minw]

Source: nemanode.org, the viewer published with Witvliet et al. (2021),
`/api/download-connectivity?datasetId=...` — the same export its own
download button produces. Records are
`{"pre", "post", "type": "chemical"|"electrical", "synapses"}`.

Covers the eight isogenic *C. elegans* of Witvliet et al. (`witvliet_2020_1`
… `_8`, 0 to 50 hours after birth) and the White et al. 1986 head series
(`white_1986_n2u`, `white_1986_jsh`), which are reconstructions of the same
volume and so are directly comparable with them.

**Only chemical synapses are used**, as everywhere in this project: gap
junctions are symmetric, so they appear as equal-weight edges in both
directions that no ordering can make forward, manufacturing recurrence out of
a connection with no direction to be wrong about. The export types every
record, so excluding them is exact.

**These are brains, not whole animals.** Witvliet reconstructed the nerve
ring, ventral ganglion and the neuropil anterior of the ventral sub-lateral
commissures. Their percentages are therefore not comparable with the
whole-animal *C. elegans* figures in `RECURRENCE.md`, which include the
ventral cord and body-wall muscle. They are comparable with each other, and
with `white_1986_n2u`, which is the same volume.

Self-loops are dropped. Connections below `minw` synapses are discarded;
default 1, matching `build_worm.py`, since this is hand-annotated rather than
automatically segmented. Pass 2 for the threshold the other connectomes use.

Pure stdlib.
"""
import csv
import json
import sys

src, out_graph, out_ann = sys.argv[1:4]
minw = int(sys.argv[4]) if len(sys.argv) > 4 else 1

with open(src, encoding="utf-8") as f:
    records = json.load(f)

pair = {}
kinds = {}
self_loops = 0
for r in records:
    kind = r.get("type", "")
    n = int(r.get("synapses", 0))
    kinds[kind] = kinds.get(kind, 0) + n
    if kind != "chemical":
        continue
    a, b = r.get("pre", "").strip(), r.get("post", "").strip()
    if not a or not b:
        continue
    if a == b:
        self_loops += n
        continue
    pair[(a, b)] = pair.get((a, b), 0) + n

kept = {k: v for k, v in pair.items() if v >= minw}
nodes = sorted({x for k in kept for x in k})
idx = {name: i for i, name in enumerate(nodes)}
tot = sum(kept.values())

with open(out_graph, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Source Node  ID", "Target Node ID", "Edge Weight"])
    for (a, b), v in sorted(kept.items(),
                            key=lambda kv: (idx[kv[0][0]], idx[kv[0][1]])):
        w.writerow([idx[a], idx[b], v])

with open(out_ann, "w", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["index", "name"])
    for name in nodes:
        w.writerow([idx[name], name])

print(f"  synapses by type: " +
      ", ".join(f"{k}={v:,}" for k, v in sorted(kinds.items())))
print(f"  self-loop synapses dropped .... {self_loops:,}")
print(f"  ordered pairs before min {minw} ... {len(pair):,}")
print(f"  connections kept .............. {len(kept):,}")
print(f"  cells with a connection ....... {len(nodes):,}")
print(f"  total weight .................. {tot:,}")
