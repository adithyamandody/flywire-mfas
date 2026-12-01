# Cycle-packing certificates

Each file is a proof. A line reads `weight id1 id2 … idk`, meaning the
directed cycle id1 → id2 → … → idk → id1 carries that weight in the packing.

If every line is a genuine directed cycle of the graph, and no connection is
used by the packing beyond its own weight, then **every ordering of that
connectome must point at least the summed weight backward** — because every
directed cycle contains at least one backward edge whatever the ordering.

Check one yourself:

```
python3 -I mfas_code/check_bound.py mfas_data/worm_graph_w2.csv certificates/celegans_min2_cycles.txt
```

It re-reads the graph and every line, and must report zero lines that are not
real cycles and zero connections used beyond their weight.

| file | graph | cycles | forces backward | of total |
|---|---|---|---|---|
| `celegans_min2_cycles.txt` | `mfas_data/worm_graph_w2.csv` | 97 | 262 | 6,875 (**3.81%**) |
| `celegans_min1_cycles.txt` | `mfas_data/worm_graph.csv` | 342 | 500 | 7,943 (6.29%) |
| `larva_cycles.txt` | `mfas_data/larva_graph.csv` | 14,554 | 35,394 | 300,177 (11.79%) |
| `hemibrain_cycles.txt` | `mfas_data/hemibrain_graph.csv` | 669,500 | 2,377,859 | 12,542,949 (**18.96%**) |
| `cook_herm_cycles.txt` | `mfas_data/cook_herm_w2.csv` | 288 | 854 | 10,028 (8.52%) |
| `cook_male_cycles.txt` | `mfas_data/cook_male_w2.csv` | 371 | 1,331 | 10,919 (**12.19%**) |
| `cook_male_shared_cycles.txt` | `mfas_data/sc_male.csv` | 103 | 386 | 4,733 (8.16%) |
| `white_shared_cycles.txt` | `mfas_data/rc_white.csv` | 87 | 237 | 4,951 (4.79%) |

Nineteen more live under `development/`, beside the orderings they bracket:
nine in `development/certificates/`, one per graph of the *C. elegans*
developmental series in `DEVELOPMENT.md`, and ten in `development/control/`
for the thinned graphs of its matched-density control. They are the smallest
in the project — 18 cycles for the sparsest control graph, 24 for the newborn
brain, 149 for the largest adult — and all but one meet their ordering
exactly, so for those the quantity is known rather than bracketed.

Ten more live under `threshold/`, one per graph of the synapse-threshold
sweep in `threshold/README.md`: six for the three whole-animal *C. elegans*
connectomes at ≥3 and ≥5, four for the *Drosophila* larva at ≥3, ≥5, ≥10 and
≥12. Four of the six worm packings meet their ordering exactly. The graphs
they pack are not stored — each is rebuilt in one command with
`mfas_code/thin.py`, and the recipe is in that file. All ten were re-verified
against freshly thinned graphs.

The larva's ≥12 packing is worth opening. It is 186 cycles, of which **101
are 2-cycles** — one for every reciprocated pair in that graph — against 282
to 333 cycles in its five nulls' packings, only 3 to 12 of them 2-cycles.
That a real graph's floor is mostly reciprocity and a rewired one's is not is
the whole of the threshold effect, and it is legible in the files.

The last four in the table above are from `WORM_SEXES.md`. The two `shared`
ones are restricted
graphs -- the *C. elegans* male and the White 1986 hermaphrodite cut down to
cells their comparison partner also has -- so their percentages are of the
restricted total and are comparable only with each other's counterpart, never
with a whole-animal figure. `mfas_code/restrict.py` rebuilds them from the
cell lists in `cellsets/`.

The male's 371 cycles forcing 1,331 units are what proves the one result in
`WORM_SEXES.md` that needs no assumption about solver effort: that floor
exceeds the backward weight of an actual ordering of every one of its five
degree-preserving nulls, so the male connectome is more irreducibly recurrent
than its own wiring statistics require.

The *C. elegans* certificate is 97 cycles. For that connectome the floor it
proves (262) equals the backward weight of the ordering in
`worm_solution_min2.csv`, so the two bounds meet and the quantity is known
exactly rather than bracketed. A determined reader could check that one by
hand.

Note which ordering: `worm_solution.csv` is the **one**-synapse graph and
has 509 backward. `worm_solution_min2.csv` is the two-synapse graph and has
262. An earlier version of this file named the wrong one.

## The large ones

The hemibrain packing is kept despite its size: 669,500 cycles, 22 MB, and
`check_bound.py` verifies it in about five seconds. The FlyWire packing is
not — at 1,596,274 cycles and 100 MB it is too large for this repository,
and only the recipe below reproduces it.

**Determinism has a limit that matters.** `bound3c` takes a time budget, and
on a graph the size of FlyWire it hits that budget mid-pass: the run behind
the published bound stopped after 108,374 of 136,648 nodes in its 3-cycle
sweep. A run that is cut off by the clock reproduces only on a machine of
the same speed under the same load, so for the two large graphs the command
below is a recipe, not a guarantee of the identical file. The small
certificates above complete well inside their budget and do reproduce
exactly.

**`bound3c` takes two optional arguments, not three.** Its usage line is
`bound3c graph.csv [seconds] [maxdepth]`. Earlier versions of this file and of
the run scripts behind several measurements passed a third number, meant as a
count of 3-cycle passes. **It was never read.** Runs recorded as "depth 6,
1 pass" and "depth 6, 3 passes" were the same run at depth 6, and the
observation that extra passes never improved a bound was an artefact of the
parameter not existing. No certificate is affected: every packing here was
verified by `check_bound.py` against the graph it packs, and a verified
packing is a valid floor whatever produced it. What the mistake cost was
solver time spent on duplicate configurations, and one false lesson about
tuning. Found and corrected 1 December 2026.

```
CYCLEFILE=cycles.txt ./mfas_code/bound3c mfas_data/graph.csv 600 6
CYCLEFILE=cycles.txt ./mfas_code/bound3c mfas_data/hemibrain_graph.csv 1800 6
```

The stored hemibrain packing is the second command. Three 1800 s runs at
different depths gave 2,377,698, 2,377,859 and 2,373,094 —
a spread of 0.04 points — so that graph's packing is near what this method
reaches at this budget, and which run is kept matters little.

The larval packing was run twice and gave identical cycle counts and an
identical bound of 35,394 — but it finishes in under two seconds, so that
test says nothing about the time-truncated runs on the larger graphs. It
was wrong of an earlier version of this file to generalise from it.
