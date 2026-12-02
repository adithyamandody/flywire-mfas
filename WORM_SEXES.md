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
./mfas_code/bound3c mfas_data/cook_male_w2.csv 45 6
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

---

# The male is not above its null. A null that keeps reciprocity reverses it.

*2 December 2026*

Everything above compares each connectome with a **degree-preserving** null
(`rewire.py`). That null destroys reciprocity: `NULLMODEL.md` measures it
falling from 9.88% of weight to 2–3% in the worm, and the male's own 31.51%
would fall just as far. Since a reciprocated pair **is** a 2-cycle, and
2-cycles supply most of every certified floor in this project, the null was
missing the main source of the thing being measured. The comparison was
therefore at risk of reporting reciprocity under the name of recurrence.

`rewire.py --keep-reciprocity` holds it fixed. Unreciprocated connections are
swapped among themselves and never allowed to create a pair; reciprocal pairs
are re-paired among themselves, {a,b} + {c,e} → {a,e} + {c,b}, each of the
four connections keeping its own source and weight. In-degree, out-degree,
out-strength, the weight multiset, the **pair count and the total reciprocated
weight** are all preserved exactly; the verifier asserts every one of them and
`--selftest` covers both modes.

Five such nulls for the Cook male, at the budget used throughout this file —
`bound3c 45 6` for floors, `springrank` + `ilsg` 120 s seed 1 for ceilings,
real and null identical. Every packing re-verified by `check_bound.py`:
0 lines that are not cycles, 0 connections used beyond their weight.

| | floor | | ceiling | |
|---|---:|---:|---:|---:|
| **real male** | 1,331 | **12.190%** | 1,337 | **12.245%** |
| null 1 | 1,378 | 12.620% | 1,500 | 13.738% |
| null 2 | 1,375 | 12.593% | 1,498 | 13.719% |
| null 3 | 1,414 | 12.950% | 1,513 | 13.857% |
| null 4 | 1,343 | 12.300% | 1,479 | 13.545% |
| null 5 | 1,349 | 12.355% | 1,493 | 13.673% |

**real / null = 0.89**, against 1.25 for the same graph with the same budget
when the null is allowed to destroy reciprocity.

And it is proved, by the same argument that proved the old result: the male's
**exhibited ordering reaches 1,337** backward, while **every null's verified
packing forces at least 1,343**. An achievable value below a proved floor is
a proof, with no assumption about how hard either side was searched. The
margin is 6 units of weight — 0.055 points — thin, but both numbers are
certificates rather than estimates.

**The male is proved *below* its null, having been proved above it.** Which
direction this comparison runs is decided by the null model, not by the
connectome.

## Where the reversal comes from

It is not that reciprocity stopped mattering. Measured on the reciprocal
pairs alone — a valid packing needing no search, since distinct pairs are
edge-disjoint 2-cycles:

| | 2-cycle weight | of total | mean balance within a pair |
|---|---:|---:|---:|
| real male | 1,159 | **10.615%** | **0.607** |
| nulls 1–5 | 923–993 | 8.45–9.09% | 0.501–0.540 |

The male's reciprocal connections are markedly more **symmetric in strength**
than chance: where a→b and b→a both exist, the weaker direction carries 61%
of the stronger, against 52% when the same connections are re-paired at
random. A pair forces `min(w_ab, w_ba)` backward, so balance converts
directly into certified recurrence, and on this measure the male is **above**
its null by a ratio of 1.22.

It loses on everything else. The packings' own composition:

| cycles of length | 2 | 3 | 4 | 5 | 6 | total |
|---|---:|---:|---:|---:|---:|---:|
| real male | 267 | 66 | 19 | 13 | 6 | 371 |
| null 4 | 267 | 57 | 51 | 53 | 70 | 498 |

Identical reciprocity, and the null still finds **174 cycles of length 4–6
against the male's 38**. Reciprocal pairs supply 87% of the male's floor and
69% of its nulls'. So the male's irreducible recurrence is almost entirely
**local**: strong, balanced, two-neuron loops, and remarkably little else.
Give a random graph the same reciprocity budget and it spends the remainder
on long-range loops the male does not have.

That is a sharper statement than the one it replaces, and it points the same
way as the rest of the project: every connectome measured here is less
globally recurrent than its own wiring statistics demand. The male looked
like the exception. It was the null that was exceptional.

## What this does and does not touch

- **"The male is above its null" is withdrawn.** It held only against a null
  that was missing the male's reciprocity.
- **Both sexes are now below their nulls**, which puts them back with the
  other four systems. See the next section for the hermaphrodite.
- **The sex difference survives in sign and loses about half its size.**
- **Nothing above this line is wrong as reported.** Those numbers are correct
  for the null they name. What changes is what a reader may conclude from
  them, and this file should not be read without this section.

## The hermaphrodite, same null, same budget

Five reciprocity-preserving nulls for the Cook hermaphrodite (209 pairs,
22.54% of weight on reciprocated connections, against the male's 267 and
31.51%), identical pipeline and budget, every packing verified.

| | floor | | ceiling | |
|---|---:|---:|---:|---:|
| **real hermaphrodite** | 852 | **8.496%** | 866 | **8.636%** |
| null 1 | 1,137 | 11.338% | 1,276 | 12.724% |
| null 2 | 1,103 | 11.000% | 1,268 | 12.644% |
| null 3 | 1,058 | 10.550% | 1,180 | 11.767% |
| null 4 | 1,123 | 11.199% | 1,260 | 12.565% |
| null 5 | 1,140 | 11.368% | 1,298 | 12.944% |

**real / null = 0.69**, against 0.87 with the reciprocity-destroying null,
and **proved below** with a margin of 192 units — real ceiling 866 against a
smallest null floor of 1,058. Where the male's proof was thin at 6 units,
this one is not close.

## The two sexes together

| | old null (reciprocity destroyed) | new null (reciprocity preserved) |
|---|---:|---:|
| *C. elegans* male | **1.25**, proved above | **0.89**, proved below |
| *C. elegans* hermaphrodite | 0.87 | **0.69**, proved below |
| **male − hermaphrodite** | **+0.380** | **+0.204** |

Three things, in order of how much they cost.

**1. "The male is above its null" is gone, and it was the null's doing.**
Not a measurement error and not a weaker effect — a reversal, proved in both
directions by certificates. Whether this comparison runs above or below 1 is
decided by which null you pick.

**2. Every connectome measured in this project is now below its null.** The
male was the one exception and the exception does not survive a null that
keeps its reciprocity. That is a cleaner statement than the one it replaces:
brains are locally recurrent and globally less recurrent than chance, and
the male is no longer a counterexample to it.

**3. The sex difference keeps its sign and loses nearly half its size**,
+0.380 → +0.204. It is still the only comparison here with reconstruction,
study and threshold all held fixed, and it still points the same way.

**The scale, measured the same way.** +0.204 has to be read against an
individual-variation floor from the *same* null, so the two isogenic Witvliet
adults were re-run under it as well (`DEVELOPMENT.md`):

| | adult 7 | adult 8 | difference | sign |
|---|---:|---:|---:|---|
| old null | 0.963 | 1.078 | **0.115** | opposite |
| new null | 0.698 | 0.728 | **0.030** | same |

Two animals of the same age and genotype, scored by one laboratory, differed
by 0.115 under the old null with one above it and one below. Under this null
they differ by **0.030** and sit on the same side. Most of that error bar was
the rewiring's own reciprocity lottery, not biology.

| | sex difference | individual-variation floor | ratio |
|---|---:|---:|---:|
| old null | +0.380 | 0.115 | 3.3× |
| **new null** | **+0.204** | **0.030** | **6.8×** |

**The sex difference shrinks and its significance nearly doubles**, because
the floor falls faster than it does. This is the one thing in this project
that a control has strengthened.

**The newborn, the other above-null claim, also falls.** Witvliet 1 reads
1.677 against the old null — further above it than the male was — and
**0.838, proved below**, against this one: the largest fall of any graph
here. Its committed certificate says why in one line: 24 cycles, all of
length 2. The newborn's entire irreducible recurrence is its reciprocal
pairs, so a null without reciprocity could not help but lose to it.

**The whole developmental series has since been re-run too**, and all eight
brains are proved below their nulls, the six previously certified above
included (`DEVELOPMENT.md`). Ten graphs re-run, ten below. **Still untested:**
the four thresholded graphs in `threshold/README.md` reading 1.4 to 2.2, and
the 0.15 reconstruction shift of Control 1 — so the White/Cook comparison
still has no validated scale even though the sex comparison now does.

## Reproducing

```
python3 -I mfas_code/rewire.py --selftest
python3 -I mfas_code/rewire.py mfas_data/cook_male_w2.csv null.csv \
    --seed 1 --keep-reciprocity
CYCLEFILE=cycles.txt ./mfas_code/bound3c null.csv 45 6
python3 -I mfas_code/check_bound.py null.csv cycles.txt
./mfas_code/springrank null.csv sr.csv 0.01 3000
./mfas_code/ilsg null.csv ord.csv 120 1 sr.csv 0 8 1 0 0 0 0 2 64 0.04 1 0.3 \
    0 -1 1 0.3 32 1 0.3 0 12 1 0.3 0 2000 1 0 0
python3 -I mfas_code/score.py null.csv ord.csv
```

Seeds 1–5, and `cook_herm_w2.csv` for the other sex. The null graphs are not
kept, as elsewhere in this project; the recipe and the seeds reproduce them.
