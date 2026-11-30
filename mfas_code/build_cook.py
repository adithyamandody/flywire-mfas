"""Build an MFAS graph from the Cook et al. 2019 C. elegans connectomes.

usage: python3 -I build_cook.py SI2.xlsx SHEET out_graph.csv out_ann.tsv [minw]

  SHEET is "herm chem synapse adjacency" or "male chem synapse adjacency".

Source: Cook et al. (2019) Nature 571:63-71, Supplementary Information 2,
downloaded from the authors' own site (wormwiring.org). Both adult sexes,
whole animal.

**Why SI 2 and not SI 5.** The headline "Connectome Adjacency Matrices"
(SI 5) cannot be used here, for two independent reasons its own legend
states: its weights are "the total number of EM serial sections of
connectivity, taking into account both the number of synapses and the sizes
of synapses", and the data "include connections added by extrapolation in
gaps where no data were available". A section count is not a synapse count,
so a fixed >=2-synapse threshold would mean something different from what it
means for White et al. 1986; and an extrapolated connection is inferred
rather than observed, which is exactly the kind of invented edge a cycle
packing would turn into certified recurrence. SI 2 gives "the number of
synapses scored between each pair of cells", does not weight by size, and
"does not include any connections inserted by extrapolation".

**Only chemical synapses are used**, as for White et al. 1986: gap junctions
are symmetric, so they appear as equal-weight edges in both directions that
no ordering can make forward, manufacturing recurrence out of a connection
with no direction to be wrong about. SI 2 keeps them in separate sheets,
so excluding them is exact rather than a filter on a merged table.

Polyads are counted once per postsynaptic cell, which is what an adjacency
matrix of a polyadic nervous system has to do and what White did too. The
legend notes this makes the matrix sum exceed the number of synapses listed
in SI 3.

Self-loops are dropped. Connections below `minw` synapses are discarded;
default 1, matching build_worm.py, because this is hand-scored rather than
automatically segmented. Pass 2 for the threshold the other connectomes use.

The two sheets are laid out differently -- the hermaphrodite carries an
extra grouping row and column for PHARYNX and the like -- so the header row
and label column are found rather than assumed, and the row and column
label sets are checked to agree.

Pure stdlib.
"""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xlsx_read import sheet_rows                                  # noqa: E402

src, sheet, out_graph, out_ann = sys.argv[1:5]
minw = int(sys.argv[5]) if len(sys.argv) > 5 else 1

rows = [r for r in sheet_rows(src, sheet)]


def looks_like_label(s):
    return bool(s) and not s.replace(".", "", 1).isdigit()


# The header row is the first with many text cells; the label column is the
# one just left of where that row's labels start.
hr = None
for i, r in enumerate(rows):
    if sum(1 for c in r if looks_like_label(c)) >= 10:
        hr = i
        break
if hr is None:
    sys.exit("no header row found")
first_label_col = next(i for i, c in enumerate(rows[hr]) if looks_like_label(c))
lc = first_label_col - 1
if lc < 0:
    sys.exit("header row starts at column 0; no room for a label column")

col_names = {}
for j in range(first_label_col, len(rows[hr])):
    nm = rows[hr][j].strip()
    if nm:
        col_names[j] = nm

row_names = {}
for i in range(hr + 1, len(rows)):
    if lc < len(rows[i]):
        nm = rows[i][lc].strip()
        if nm:
            row_names[i] = nm

cols, rws = set(col_names.values()), set(row_names.values())
print(f"sheet {sheet!r}")
print(f"  header row {hr}, label column {lc}")
print(f"  {len(col_names)} column labels, {len(row_names)} row labels")
print(f"  labels only in rows: {len(rws - cols)}   only in columns: {len(cols - rws)}")
if not rws or not cols:
    sys.exit("could not read labels")

pair = {}
self_loops = 0
cells_seen = 0
for i, a in row_names.items():
    r = rows[i]
    for j, b in col_names.items():
        if j >= len(r):
            continue
        v = r[j].strip()
        if not v:
            continue
        try:
            n = int(float(v))
        except ValueError:
            continue
        if n <= 0:
            continue
        cells_seen += n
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

print(f"  synapse-contacts in matrix .... {cells_seen:,}")
print(f"  self-loop contacts dropped .... {self_loops:,}")
print(f"  ordered pairs before min {minw} ... {len(pair):,}")
print(f"  connections kept .............. {len(kept):,}")
print(f"  cells with a connection ....... {len(nodes):,}")
print(f"  total weight .................. {tot:,}")
