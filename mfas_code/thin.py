"""Drop every connection below a synapse threshold.

usage: python3 -I thin.py graph.csv minw out.csv [ann_in.tsv ann_out.tsv]

The graphs in this project are already built at >=2 synapses per connection.
Raising that threshold is the sweep in `threshold/README.md` and in the
matched-density control of `DEVELOPMENT.md`, so it needs to be one command
and not an inline script someone has to trust.

Node ids are **kept as they are**. A cell that loses all its connections
simply stops appearing, which is what every other tool here expects: nothing
in the pipeline reads a node list, so renumbering would only break the
annotation files and the stored orderings. An ordering may therefore name
cells the thinned graph no longer has, and `score.py` ignores those.

**The thinned graph is a different measurement, not a cleaned-up version of
the same one.** Both the numerator and the denominator change, and the
degree-preserving null has to be rebuilt from the thinned graph rather than
carried over -- the whole point of the sweep is that a thinned null loses its
cycles much faster than a thinned connectome loses its reciprocity.

Optionally copies the annotation file through, restricted to the cells that
survive, so `restrict.py` and the biology scripts still work downstream.

Pure stdlib.
"""
import csv
import sys

src, minw, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
ann_in = sys.argv[4] if len(sys.argv) > 4 else None
ann_out = sys.argv[5] if len(sys.argv) > 5 else None

with open(src, newline="") as f:
    r = csv.reader(f)
    header = next(r)
    rows = [(a, b, int(w)) for a, b, w in r]

kept = [(a, b, w) for a, b, w in rows if w >= minw and a != b]
nodes = {x for a, b, _ in kept for x in (a, b)}

with open(out, "w", newline="") as f:
    w_ = csv.writer(f)
    w_.writerow(header)
    w_.writerows(kept)

if ann_in and ann_out:
    with open(ann_in, newline="") as f:
        r = csv.reader(f, delimiter="\t")
        ah = next(r)
        arows = [row for row in r if row and row[0] in nodes]
    with open(ann_out, "w", newline="") as f:
        w_ = csv.writer(f, delimiter="\t")
        w_.writerow(ah)
        w_.writerows(arows)

before, after = sum(w for _, _, w in rows), sum(w for _, _, w in kept)
allnodes = {x for a, b, _ in rows for x in (a, b)}
print(f"  connections .... {len(rows):,} -> {len(kept):,}")
print(f"  cells .......... {len(allnodes):,} -> {len(nodes):,}")
print(f"  weight ......... {before:,} -> {after:,} ({100*after/before:.1f}% kept)")
print(f"  conns per cell . {len(rows)/len(allnodes):.2f} -> {len(kept)/len(nodes):.2f}")
