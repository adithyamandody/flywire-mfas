# Two sexes and two reconstructions of the same worm

*30 November 2026*

The four systems in `RECURRENCE_PAPER.md` all sit **below** their
degree-preserving nulls: worm 0.64, larva 0.67, FlyWire 0.79, hemibrain 0.90.
Every brain measured so far is less irreducibly recurrent than its own wiring
statistics demand. This adds a fifth system that is not.

Cook et al. (2019) published whole-animal connectomes of **both** *C. elegans*
sexes, scored by one laboratory with one method. That gives two things this
project has never had: a sex comparison with the reconstruction held fixed,
and — against White et al. 1986 — a reconstruction comparison with the animal
held fixed.

## Where the numbers come from

Cook's headline "Connectome Adjacency Matrices" (SI 5) **cannot be used
here**, for two reasons its own legend gives. Its weights are "the total
number of EM serial sections of connectivity, taking into account both the
number of synapses and the sizes of synapses" — a section count, not a
synapse count, so a fixed ≥2-synapse threshold would not mean what it means
for White. And the data "include connections added by extrapolation in gaps
where no data were available" — an inferred edge is exactly what a cycle
packing would turn into certified recurrence.

**SI 2 is used instead**: "the number of synapses scored between each pair of
cells", not weighted by size, and it "does not include any connections
inserted by extrapolation". Chemical synapses only, as everywhere in this
project — SI 2 keeps gap junctions in separate sheets, so excluding the
symmetric ones is exact rather than a filter on a merged table.

Everything below is at ≥2 synapses, the threshold the other connectomes use.
Nulls are five degree-preserving rewirings per graph, with real and null run
through the identical solver and packing budget.

## The whole animals

| | cells | conns/cell | floor | ceiling | null ceiling | real/null |
|---|---:|---:|---:|---:|---:|---:|
| White 1986 hermaphrodite | 297 | 4.44 | **3.81%** | 3.83% | 6.11% [5.73–6.52] | **0.63** |
| Cook 2019 hermaphrodite | 344 | 5.80 | 8.52% | 8.65% | 9.89% [9.50–10.76] | 0.87 |
| Cook 2019 male | 318 | 6.15 | **12.17%** | 12.33% | 9.86% [9.65–10.00] | **1.25** |

Read naively this says the male is half again as recurrent as the
hermaphrodite. **The control below shows that reading is wrong.**

Every figure in that table is at **equal solver effort**, because it sits
beside a null column and the comparison is only meaningful if real and null
were solved the same way (see `parity/README.md`). Run harder, the brackets
tighten slightly: White's closes exactly to **3.81%**, floor meeting ceiling
as it does in `RECURRENCE.md`; Cook's hermaphrodite becomes [8.52%, 8.64%]
and the male [12.19%, 12.26%]. None of that moves any conclusion here.

## Control 1: the same animal, two reconstructions

White and Cook share 273 cells once names are normalised (`AS1` and `AS01`
are one cell; matching naively loses 50 of 297 and invents a coverage
difference that is not there). Restricted to exactly those cells:

| | cells | conns/cell | floor | ceiling | real/null |
|---|---:|---:|---:|---:|---:|
| White 1986 | 273 | 4.08 | 4.79% | 4.81% | **0.78** |
| Cook 2019 | 273 | 6.20 | 9.83% | 9.99% | 0.93 |

**The measure more than doubles between two reconstructions of the same
animal on the same cells.** Cook scored about 50% more connections among
those 273 cells than White did — 4.08 against 6.20 per cell — and
irreducible recurrence followed.

This is a larger dataset effect than anything in `AUDIT.md`, which flags a
2.7-point FlyWire/hemibrain disagreement as nearly half the biological
signal. Here the same animal moves 5.0 points, from 4.79% to 9.83%.

## Control 2: the two sexes, on the cells they share

The sexes share 210 cells. Restricted to those:

| | cells | conns/cell | floor | ceiling | null ceiling | real/null |
|---|---:|---:|---:|---:|---:|---:|
| Cook hermaphrodite | 210 | 6.51 | 10.52% | 10.72% | 10.62% [10.03–11.16] | 1.01 |
| Cook male | 209 | 4.00 | 8.16% | 8.20% | 6.74% [5.75–7.50] | **1.22** |

**The whole-animal result reverses.** On shared cells the hermaphrodite is
the more recurrent of the two, 10.52% against 8.16%. The male's whole-animal
figure is produced by male-specific circuitry — 40.5% of its scored chemical
synapses are in the male tail series N930 — and not by the nervous system the
two sexes have in common.

What does *not* reverse is the comparison against the null. The male's shared
subgraph is much sparser than the hermaphrodite's (4.00 against 6.51
connections per cell), so its null is correspondingly lower, and relative to
its own degree sequence the male stays above: 1.22 against 1.01.

## What is proved and what is estimated

Four of these separations are **proved**, not estimated. A certified floor is
a lower bound on every ordering; an exhibited ordering is an upper bound. When
a real floor exceeds every null's ceiling — or a real ceiling falls below
every null's floor — the comparison needs no assumption about solver effort.

| case | real | null bound | margin | direction |
|---|---|---|---:|---|
| Cook male, whole animal | floor 12.171% | max null ceiling 10.001% | 2.17 pt | real **above** null |
| Cook male, shared cells | floor 8.156% | max null ceiling 7.501% | 0.65 pt | real **above** null |
| White herm, whole animal | ceiling 3.811% | min null floor 4.655% | 0.83 pt | real **below** null |
| White herm, shared cells | ceiling 4.807% | min null floor 5.049% | 0.24 pt | real **below** null |

Every packing above was re-verified by `check_bound.py` with zero invalid
cycles and zero over-used connections.

Cook's hermaphrodite is **not** proved in either direction — 0.87 whole,
0.93 on the 273 shared cells, 1.01 on the 210 — and sits near its null.

So the one durable claim is this: **the *C. elegans* male is provably more
irreducibly recurrent than its own degree sequence requires, and it holds
whether or not male-specific circuitry is included.** Every other whole
animal measured here, the hermaphrodite of the same species in the same
reconstruction included, is at or below its null.

> **Later the same day, this stopped being unique.** `DEVELOPMENT.md`
> measures the eight brains of Witvliet et al. (2021) and finds **five of
> them proved above their nulls**, the newborn at 1.68 — further above than
> the male. When this document was written the male was the only system in
> the project on that side of its null; it is now one of six, and the
> sentence above has been narrowed to say only what it still shows. The
> male's own numbers are unchanged.

## The one thing here that survives re-thresholding

Added 30 November, after `DEVELOPMENT.md` found that the real/null ratio
climbs steeply with the synapse threshold. Re-measuring all three
whole-animal graphs at ≥3 and ≥5 with the nulls rebuilt each time
(`threshold/README.md`):

| real/null | ≥2 | ≥3 | ≥5 |
|---|---:|---:|---:|
| White 1986 hermaphrodite | 0.625 | 0.712 | 1.111 |
| Cook 2019 hermaphrodite | 0.872 | 0.921 | **1.431** |
| Cook 2019 male | **1.252** | **1.446** | **2.159** |
| **male − hermaphrodite** | **+0.380** | **+0.525** | **+0.728** |

Every absolute ratio moves by half a point or more, and the White
hermaphrodite stops being below its null at all. **The sex difference keeps
its sign at every threshold and grows.** That is what a matched comparison
buys: whatever thresholding does to a connectome's ratio it does to both
sexes at once, because both were scored by one laboratory and cut at the same
place.

So the result of this document is the *difference*, not either ratio. "The
male is at 1.25" is a statement about the Cook male connectome at ≥2
synapses. "The male sits above the hermaphrodite against their own degree
sequences" is a statement that survived every test applied to it.

## The caveat that limits all of it

Control 1 measures how much this quantity moves when the same animal is
rescored: the ratio goes 0.78 → 0.93, a shift of 0.15. Control 2 measures the
sex difference within one reconstruction: 1.01 → 1.22, a shift of 0.21.

**The sex effect is only slightly larger than the reconstruction effect.** The
sex comparison is the sound one, because both sexes come from one laboratory
and one method — but the male has been reconstructed once, ever. Nothing here
says a second reconstruction of the male would also land above its null; what
it says is that *this* male connectome does, provably, against its own nulls.

Two further limits. The male's anterior is not a coverage hole — SI 3 records
5,594 chemical synapses for the male head series N2Y against 6,245 for the
hermaphrodite's main series N2U — but coverage is not identical either, and a
restricted graph's recurrence is comparable only with another graph restricted
the same way, never with a whole-animal figure. And the hermaphrodite's
White-1986 graph lumps every body-wall muscle into one `LEGACYBODYWALLMUSCLES`
node where Cook names them individually; the 273-cell control excludes that
node, which is part of why White's restricted figure (4.79%) is above its
whole-animal one (3.81%).

## Reproducing

```
python3 -I mfas_code/build_cook.py "SI 2 Synapse adjacency matrices.xlsx" \
    "male chem synapse adjacency" mfas_data/cook_male_w2.csv \
    mfas_data/cook_male_ann_w2.tsv 2
./mfas_code/bound3c mfas_data/cook_male_w2.csv 45 6 1
python3 -I mfas_code/check_bound.py mfas_data/cook_male_w2.csv cycles.txt
python3 -I mfas_code/restrict.py mfas_data/cook_male_w2.csv \
    mfas_data/cook_male_ann_w2.tsv shared_cells.txt \
    mfas_data/sc_male.csv mfas_data/sc_male_ann.tsv
```

SI 2 is at `wormwiring.org/si/`, released by the authors under the paper.
`mfas_code/xlsx_read.py` reads the workbook; it is pure stdlib, like
everything else here.

Nothing above has to be re-run to be checked. Every floor is certified in
`certificates/` (`cook_herm_cycles.txt`, `cook_male_cycles.txt`,
`cook_male_shared_cycles.txt`, `white_shared_cycles.txt`) and every ceiling
is proved by a committed ordering — `cook_herm_solution.csv` and
`cook_male_solution.csv` at the root, the four restricted ones in
`controls/`. The shared cell lists are in `cellsets/`.

Data: Cook et al. 2019, *Nature* 571:63–71, SI 2 (corrected tables at
wormwiring.org); White et al. 1986 via the OpenWorm Connectome Toolbox.
