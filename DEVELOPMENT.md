# Eight reconstructions of one brain: the first error bar, and a ratio that moves with the threshold

*30 November 2026*

Every number in `RECURRENCE_PAPER.md` is a single measurement of a single
connectome. None of them has an error bar, because until now there was
nothing to put one on: one worm, one larva, one fly brain, each reconstructed
once.

Witvliet et al. (2021) reconstructed the *C. elegans* brain **eight times** —
the same volume in eight isogenic animals aged 0 to 50 hours after birth,
scored by one laboratory with one method. Two of those animals are adults of
the same age. That pair is the thing this project has never had: **two
measurements that ought to give the same answer.** Whatever they differ by is
the floor under every difference reported anywhere else in this repository.

*(2 December 2026: most of that 0.116 turned out to be the null model. Under
a null that preserves reciprocity the same two animals differ by **0.030**
and fall on the same side of it — see the last section of this file. The
0.116 below is correct for the null it names and is the number the rest of
this document uses.)*

They differ by **0.96 points of irreducible recurrence and 0.116 in the
real/null ratio.**

## Where the numbers come from

The NemaNode export published with the paper
(`/api/download-connectivity?datasetId=…`, the same file its download button
produces), built by `mfas_code/build_witvliet.py`. Chemical synapses only, as
everywhere in this project: gap junctions are symmetric and appear as
equal-weight pairs in both directions that no ordering can make forward,
manufacturing recurrence out of connections with no direction to be wrong
about. The export types every record, so excluding them is exact. Self-loops
dropped, connections below two synapses discarded.

Three things about these graphs matter before any number is read.

**They are brains, not whole animals.** Witvliet reconstructed the nerve ring,
ventral ganglion and the neuropil anterior of the ventral sub-lateral
commissures. The whole-animal *C. elegans* figures in `RECURRENCE.md` and
`WORM_SEXES.md` include the ventral cord and the full musculature. The
percentages here are **not comparable** with those. They are comparable with
each other, and with `white_1986_n2u`, which is the same volume.

**They contain muscle, and muscle is a pure sink.** Body-wall muscles are
named individually (`BWM-DL01` …) and take 8–19% of all weight while sending
none: 0.0% of weight originates at a muscle in every graph here. Dead weight
of that kind can never be backward, so it depresses the raw percentages. It
does not distort the real/null comparison, because the rewiring preserves
every node's in- and out-degree and so leaves muscle a pure sink in the nulls
too.

**`white_1986_n2u` is not purely White 1986.** NemaNode distributes that
dataset as White's neuronal reconstruction with muscle connectivity added by
the Zhen lab in 2020, and its own legend says so. It is used here as the
second reconstruction of the adult head, which is what it is, and not as an
independent copy of White et al. 1986.

## The series

| graph | dataset | age | cells | conns/cell | weight | floor | ceiling |
|---|---|---|---:|---:|---:|---:|---:|
| `wv1` | Witvliet 1 (L1) | ~0 h | 149 | 2.17 | 844 | **6.517%** | 6.517% |
| `wv2` | Witvliet 2 (L1) | ~5 h | 168 | 2.68 | 1,360 | **6.324%** | 6.324% |
| `wv3` | Witvliet 3 (L1) | ~8 h | 176 | 2.87 | 1,621 | **6.786%** | 6.786% |
| `wv4` | Witvliet 4 (L1) | ~16 h | 184 | 3.27 | 2,243 | **8.159%** | 8.159% |
| `wv5` | Witvliet 5 (L2) | ~23 h | 198 | 3.96 | 3,386 | **7.177%** | 7.177% |
| `wv6` | Witvliet 6 (L3) | ~27 h | 209 | 4.18 | 3,805 | **6.439%** | 6.439% |
| `wv7` | Witvliet 7 (adult) | ~50 h | 216 | 5.68 | 6,491 | 7.564% | 7.611% |
| `wv8` | Witvliet 8 (adult) | ~50 h | 215 | 5.82 | 7,036 | **8.570%** | 8.570% |
| `n2u` | White 1986 (adult) | adult | 212 | 4.33 | 3,828 | **3.788%** | 3.788% |

**Eight of the nine are exact.** The packing forces exactly what an ordering
achieves, so there is no residual uncertainty in those rows at all. Only
`wv7` is bracketed, by three units of weight out of 6,491 — 0.05 points.

These are the smallest certificates in the project: 24 cycles for the
newborn, 149 for the larger adult. The newborn's proof fits on a page.

## Against their own nulls

Five degree-preserving rewirings per graph, real and null through the
identical solver and packing budget (`parity/README.md` says why that
matters).

| graph | age | real | null ceiling | real/null | |
|---|---|---:|---|---:|---|
| `wv1` | ~0 h | 6.517% | 3.886% [3.55–4.27] | **1.677** | proved above |
| `wv2` | ~5 h | 6.324% | 4.897% [4.49–5.51] | **1.291** | proved above |
| `wv3` | ~8 h | 6.786% | 5.071% [4.50–5.55] | **1.338** | proved above |
| `wv4` | ~16 h | 8.159% | 5.778% [4.86–6.87] | **1.412** | proved above |
| `wv5` | ~23 h | 7.177% | 6.178% [5.43–6.97] | **1.162** | proved above |
| `wv6` | ~27 h | 6.439% | 6.171% [5.52–6.89] | 1.043 | |
| `wv7` | ~50 h | 7.611% | 7.906% [7.27–8.40] | 0.963 | |
| `wv8` | ~50 h | 8.570% | 7.948% [7.29–8.78] | 1.078 | |
| `n2u` | adult | 3.788% | 4.932% [3.97–5.62] | 0.768 | |

The newborn brain at **1.677** is the most extreme value this project has
measured in either direction, in any system.

## Two identical worms

`wv7` and `wv8` are isogenic animals of the same age, the same volume, the
same laboratory, the same method, the same year. Everything that could be
held fixed was held fixed.

| | `wv7` | `wv8` | difference |
|---|---:|---:|---:|
| cells | 216 | 215 | 1 |
| connections per cell | 5.68 | 5.82 | 0.14 |
| total weight | 6,491 | 7,036 | 545 |
| irreducible recurrence | 7.611% | 8.570% | **0.96 points** |
| real/null ratio | 0.963 | 1.078 | **0.116** |

One of the two sits above its null and the other below. **The sign of the
central comparison in `RECURRENCE_PAPER.md` is not stable between two worms
that differ by nothing anyone can name.**

That is a noise floor, not an error bar — two animals give a range, not a
standard deviation — but it is a measured one, and it is the first the
project has. Against it:

| claim | size in the ratio | vs 0.116 | |
|---|---:|---:|---|
| *C. elegans* male vs hermaphrodite, whole animal | 0.38 | 3.3× | survives |
| male vs hermaphrodite, shared cells | 0.21 | 1.8× | marginal |
| White vs Cook, same animal rescored | 0.15 | 1.3× | **inside the noise** |
| White vs Witvliet, same volume (below) | 0.25 | 2.2× | survives |

The third row is a correction to this project's own writing. §4 of
`RECURRENCE_PAPER.md` offered the White-to-Cook shift of 0.15 as *the*
sharpest limit on reading any single ratio. It is barely larger than the
difference between two worms from the same plate, so it cannot do that work.
The limit is real; it is just not the one that bites hardest, and it was
over-read.

## Five brains proved above their nulls

A certified floor is a lower bound on *every* ordering; an exhibited ordering
is an upper bound. When the real floor exceeds the backward weight of an
ordering we actually hold for every one of the nulls, the comparison needs no
assumption about how hard the solver was run. Because rewiring preserves
total weight, both sides share a denominator and the margin can be stated in
raw units:

A proof of this kind is always against the ensemble actually drawn, and the
worst case of an ensemble grows as the ensemble does. So the five were run
again with the ensemble quadrupled, 20 degree-preserving rewirings each
instead of 5, everything else identical:

| graph | real floor | worst of 5 nulls | worst of 20 | margin at 5 | margin at 20 |
|---|---|---|---|---:|---:|
| `wv1` | 55 / 844 (6.517%) | 36 (4.265%) | 42 (4.976%) | 2.25 pt | 1.54 pt |
| `wv2` | 86 / 1,360 (6.324%) | 75 (5.515%) | 83 (6.103%) | 0.81 pt | **0.22 pt** |
| `wv3` | 110 / 1,621 (6.786%) | 90 (5.552%) | 100 (6.169%) | 1.23 pt | 0.62 pt |
| `wv4` | 183 / 2,243 (8.159%) | 154 (6.866%) | 161 (7.178%) | 1.29 pt | 0.98 pt |
| `wv5` | 243 / 3,386 (7.177%) | 236 (6.970%) | 238 (7.029%) | 0.21 pt | **0.15 pt** |

**All five still hold, and every margin shrank.** Two of them are now thin:
`wv2` clears its worst null by three units of weight and `wv5` by five. Those
two should be read as "survived twenty draws", not as statements about every
rewiring of those graphs. `wv1`, `wv3` and `wv4` are comfortable.

The ratios in the table above are unaffected: recomputing each null mean over
all twenty moves them by at most 0.028 (`wv1` 1.677 → 1.690, `wv2` 1.291 →
1.263), far inside the 0.116 floor. The five-null means reported throughout
are good; it is the *worst* case, not the mean, that moves with ensemble size.

Every packing was re-verified cycle by cycle and every ordering re-scored by
`mfas_code/score.py`, which re-reads graph and ordering from disk and shares
no code with the solver.

Before today the *C. elegans* male was the only system in this project proved
above its own degree sequence. It is now one of six — sixteen, counting the
ten thinned graphs of the control below, every one of which is also proved
above and, as it happens, exact.

## The trend, and why it is not called development

The ratio falls as the animals age: 1.677 at birth to 1.043, 0.963 and 1.078
in the adults. Spearman correlation with age is **−0.862**.

It falls just as cleanly against connections per cell: Spearman **−0.833**.

And age and connections per cell are themselves correlated at Spearman
**+0.994** across these eight animals. The brain gets denser as it gets older,
so in this series *older* and *denser* are very nearly the same variable, and
no correlation can tell them apart. Density has already explained away one
claim in this project — §3.2 of `RECURRENCE_PAPER.md` withdrew a size result
for exactly this reason — so a developmental reading cannot simply be
asserted here.

### The matched-density control

So the obvious control was run. Each of the two adults was re-measured at
raised synapse thresholds, which puts it at the density of a younger brain,
and its nulls were rebuilt from the thinned graph. Everything ran through the
same solver and packing budget as the series itself.

Thinning an adult is **not** a model of being young. It keeps the adult's
strongest connections and discards its weakest, where a newborn is missing
the connections it has not yet grown. What it does answer is the question
actually at issue: does a graph of that density, from this reconstruction,
sit above its null?

| threshold | cells | conns/cell | real | null ceiling | real/null | |
|---|---:|---:|---:|---|---:|---|
| adult 7, ≥3 | 212 | 3.98 | 6.535% | 5.728% | 1.141 | proved above |
| adult 7, ≥4 | 203 | 3.24 | 6.060% | 4.043% | 1.499 | proved above |
| adult 7, ≥5 | 197 | 2.62 | 6.086% | 4.186% | 1.454 | proved above |
| adult 7, ≥6 | 186 | 2.14 | 5.734% | 2.912% | **1.969** | proved above |
| adult 7, ≥7 | 173 | 1.84 | 4.976% | 2.612% | 1.905 | proved above |
| adult 8, ≥3 | 212 | 4.10 | 7.656% | 5.853% | 1.308 | proved above |
| adult 8, ≥4 | 207 | 3.26 | 7.282% | 4.834% | 1.507 | proved above |
| adult 8, ≥5 | 201 | 2.78 | 7.234% | 4.130% | 1.752 | proved above |
| adult 8, ≥6 | 189 | 2.42 | 7.063% | 4.157% | 1.699 | proved above |
| adult 8, ≥7 | 176 | 2.10 | 6.950% | 3.305% | **2.103** | proved above |

Matched against the young brains at the same density:

| young brain, as published | adult thinned to that density | difference |
|---|---|---:|
| `wv1`, 2.17 conns/cell, **1.677** | adult 7 at ≥6, 2.14, **1.969** | −0.29 |
| `wv2`, 2.68, 1.291 | adult 7 at ≥5, 2.62, 1.454 | −0.16 |
| `wv3`, 2.87, 1.338 | adult 8 at ≥5, 2.78, 1.752 | −0.41 |
| `wv4`, 3.27, 1.412 | adult 8 at ≥4, 3.26, 1.507 | −0.10 |
| `wv5`, 3.96, 1.162 | adult 7 at ≥3, 3.98, 1.141 | +0.02 |
| `wv6`, 4.18, 1.043 | adult 8 at ≥3, 4.10, 1.308 | −0.27 |

**In five of six pairs the thinned adult sits above the young brain of the
same density**, by 0.10 to 0.41; in the sixth they differ by 0.02, far inside
the 0.116 individual-variation floor. In no pair is the young brain
meaningfully higher. All ten thinned graphs are proved above their nulls, and
the two sparsest reach 1.969 and 2.103 — above the newborn's 1.677.

**An adult brain cut down to a newborn's density is further above its null
than the newborn is.** Nothing in the age trend requires an immature nervous
system, so the developmental reading is withdrawn. The series stays as a
measurement of how far this ratio moves, which is what it is good for.

### What that does to the threshold

The thinned rows are also a threshold sweep, and they say something this
project had assumed the other way round. §4 of `RECURRENCE_PAPER.md` argued
that the real/null ratio should be *more* robust to the synapse threshold
than the raw percentages, because the null is rebuilt from whatever graph the
threshold produces.

It is less robust, by a lot:

| | ≥2 | ≥3 | ≥4 | ≥5 | ≥6 | ≥7 |
|---|---:|---:|---:|---:|---:|---:|
| adult 7, real | 7.611% | 6.535% | 6.060% | 6.086% | 5.734% | 4.976% |
| adult 7, ratio | 0.963 | 1.141 | 1.499 | 1.454 | **1.969** | 1.905 |
| adult 8, real | 8.570% | 7.656% | 7.282% | 7.234% | 7.063% | 6.950% |
| adult 8, ratio | 1.078 | 1.308 | 1.507 | 1.752 | 1.699 | **2.103** |

The raw value drifts down by two or three points; the ratio climbs by a full
point and crosses 1 immediately. The reason is visible in the reciprocity:

| | ≥2 | ≥3 | ≥5 | ≥7 |
|---|---:|---:|---:|---:|
| adult 7 real / its nulls | 6.0× | 7.8× | 7.7× | 6.7× |
| adult 8 real / its nulls | 6.9× | 7.4× | 6.9× | 7.6× |

A reciprocated pair is a 2-cycle and survives thinning, where a sparse random
graph simply runs out of cycles: adult 7's null ceiling falls from 7.906% to
2.612% while the real graph only falls from 7.611% to 4.976%. The ratio is
the quotient of a slow decline and a collapse.

**The excess above is not the mechanism, though, and this paragraph said it
was until 1 December 2026.** Extending the sweep to the *Drosophila* larva
(`threshold/README.md`) found the graph with the largest excess in the
project — 12.5 to 15.1 times its nulls, against the six to eight here — and
the smallest movement, +0.17 against the +0.49 to +0.91 of the whole-animal
worms. What tracks the movement is the share of the certified floor that
reciprocal pairs supply unaided: 80–94% in *C. elegans*, 55–76% in the larva.
A floor that is already almost all 2-cycles has nothing left to lose.

**So the ratio is a property of a graph as reconstructed and thresholded, not
of a nervous system.** Two ratios are comparable only when threshold and
reconstruction are held fixed — which is true of the two Cook sexes, and of
almost nothing else in this repository. Matching density alone does not do
it: the same sweep puts five graphs inside one narrow density band with
ratios from 0.712 to 2.159.

That was worth testing on the whole-animal graphs this project actually
publishes, and it is in `threshold/README.md`. It holds there and it bites
harder: every one of the three whole-animal *C. elegans* ratios rises by half
a point or more between ≥2 and ≥5 synapses, the White hermaphrodite stops
being below its null, and Cook's hermaphrodite reverses to a proved 1.431.
The one thing that keeps its sign at every threshold is the male-minus-
hermaphrodite difference: +0.380, +0.525, +0.728.

## The same volume, thirty-three years apart

`n2u` and `wv8` are reconstructions of the same part of the same adult animal
by different laboratories in 1986 and 2021. They need no restriction to be
compared: they share **210 cells** out of 212 and 215. The two they do not
share are two body-wall muscles and four sheath glia.

| | cells | conns/cell | recurrence | real/null |
|---|---:|---:|---:|---:|
| `n2u` (White 1986) | 212 | 4.33 | 3.788% | 0.768 |
| `wv7` (Witvliet 2021) | 216 | 5.68 | 7.611% | 0.963 |
| `wv8` (Witvliet 2021) | 215 | 5.82 | 8.570% | 1.078 |

Witvliet scored 31% and 34% more connections per cell among nearly the same
cells, and irreducible recurrence slightly more than doubled. The ratio moved
by 0.195 and 0.310 — **0.25 against the mean of the two adults**, which is
more than twice the difference between those two adults themselves.

This is the third independent demonstration of the reconstruction effect in
this project, after the 2.7-point FlyWire/hemibrain disagreement in
`AUDIT.md` and the White/Cook 273-cell control in `WORM_SEXES.md`. It is the
cleanest of the three, because it needs no cell-set surgery at all.

It also breaks any simple density story, in the opposite direction from the
one above. At 4.33 connections per cell `n2u` is sparser than `wv6` (4.18 is
close, 1.043) and denser than `wv5` (3.96, 1.162), yet it reads 0.768 —
below every Witvliet brain by a wide margin. Sparseness alone does not raise
this ratio; something about how a dataset is scored moves it as well.

## Reciprocity

Weight on reciprocated connections, real against the five nulls:

| graph | real | nulls |
|---|---:|---|
| `wv1` | 15.2% | 1.1–4.6% |
| `wv2` | 15.1% | 1.9–3.1% |
| `wv3` | 17.5% | 1.0–4.1% |
| `wv4` | 20.9% | 1.2–4.1% |
| `wv5` | 18.7% | 1.2–3.9% |
| `wv6` | 17.0% | 2.0–3.9% |
| `wv7` | 20.3% | 2.4–3.9% |
| `wv8` | 23.8% | 2.9–4.3% |
| `n2u` | 9.9% | 1.7–3.6% |

Every real graph carries four to fifteen times the reciprocated weight of its
own nulls, the same contrast §3.4 of `RECURRENCE_PAPER.md` reports for the
six larger systems. What differs is the outcome. There the systems carrying
heavy reciprocity still finished *below* their nulls, and the paper read that
as brains arranging their recurrence so a hierarchy can absorb it. These
young brains carry the same excess reciprocity and finish *above*. Whatever
that arrangement is, the newborn does not have it yet — which is a reading,
not a result, and is offered as one.

## What this does to `RECURRENCE_PAPER.md`

Three things change.

**The male is not unique.** The paper claimed it was the one nervous system
measured here that sits above its own degree sequence, and said so in its
title. Five developing brains of the same species are above it too, all five
proved, and the newborn is further above than the male is. That claim is
withdrawn, not hedged. The male's own measurement stands exactly as
reported — its floor still exceeds every null's ceiling by 2.17 points — and
the male/hermaphrodite comparison is the one ratio comparison in the project
that holds reconstruction *and* density fixed, so it is also the one that
survives everything below.

**The ratio is not robust to the synapse threshold**, and the paper said it
was. That sentence is withdrawn from §4 and the correction is stated there.

**The ratio is not a property of a nervous system.** It is a property of a
connectome as reconstructed and thresholded. Between two isogenic animals it
moves 0.116; between two reconstructions of one volume, 0.25; across the
synapse threshold on one animal, a full point. The paper's headline — five of
six whole nervous systems below their own degree sequences at a threshold of
two synapses — is a statement about those six graphs as they were built, and
is now written that way.

## Reproducing

```
python3 -I mfas_code/build_witvliet.py witvliet_2020_8.json \
    mfas_data/wv8_w2.csv mfas_data/wv8_ann_w2.tsv 2
./mfas_code/solve mfas_data/wv8_w2.csv wv8_ord.csv 20 1
CYCLEFILE=cyc.txt ./mfas_code/bound3c mfas_data/wv8_w2.csv 30 6
python3 -I mfas_code/rewire.py mfas_data/wv8_w2.csv wv8_n1.csv --seed 1
```

Nothing above has to be re-run to be checked. The nine orderings are in
`development/`, the nine packings in `development/certificates/`:

```
python3 -I mfas_code/score.py mfas_data/wv8_w2.csv development/wv8_ord.csv
python3 -I mfas_code/check_bound.py mfas_data/wv8_w2.csv \
    development/certificates/wv8_cycles.txt
```

Data: Witvliet D, Mulcahy B, Mitchell JK, Meirovitch Y, Berger DR, Wu Y,
Liu Y, Koh WX, Parvathala R, Holmyard D, Schalek RL, Shavit N, Chisholm AD,
Lichtman JW, Samuel ADT, Zhen M. Connectomes across development reveal
principles of brain maturation. *Nature* **596**, 257–261 (2021), via
nemanode.org. White et al. 1986 adult head as distributed by the same viewer,
with muscle connectivity from the Zhen lab.


---

# The error bar was mostly the null model

*2 December 2026*

Every ratio above compares a brain with a degree-preserving rewiring, which
destroys reciprocity. Reciprocated pairs are 2-cycles and supply most of
every certified floor here, so that null was missing the main source of what
it stood in for; `WORM_SEXES.md` has the argument and the method.
`rewire.py --keep-reciprocity` holds the reciprocal-pair count and the total
reciprocated weight exactly fixed.

**All eight** re-run under it, at this file's own budgets (`bound3c 30 6`,
`solve` 20 s, five nulls each), every packing verified — 0 lines that are not
cycles, 0 connections used beyond their weight:

| graph | age | conns/cell | old null | **new null** | | fall |
|---|---|---:|---:|---:|---|---:|
| `wv1` | ~0 h | 2.17 | **1.677** ↑ | **0.838** | proved below | **0.839** |
| `wv2` | ~5 h | 2.68 | **1.291** ↑ | **0.798** | proved below | 0.493 |
| `wv3` | ~8 h | 2.87 | **1.338** ↑ | **0.791** | proved below | 0.547 |
| `wv4` | ~16 h | 3.27 | **1.412** ↑ | **0.828** | proved below | 0.584 |
| `wv5` | ~23 h | 3.96 | **1.162** ↑ | **0.761** | proved below | 0.401 |
| `wv6` | ~27 h | 4.18 | 1.043 | **0.713** | proved below | 0.330 |
| `wv7` | ~50 h | 5.68 | 0.963 | **0.698** | proved below | 0.265 |
| `wv8` | ~50 h | 5.82 | **1.078** ↑ | **0.728** | proved below | 0.350 |

↑ marks the six this file previously certified as **above** their nulls.
**Every one of them reverses, and all eight are now proved below** — the
proof in each case being an exhibited ordering whose backward weight falls
under the verified packing floor of all five nulls, margins 12 to 56 units.
Nothing in this project is above its null any more.

## The newborn

It falls furthest of any graph in this project, and its own certificate says
why in one line:

```
cycles read: 24
  by length: 2:24
```

**The newborn's entire irreducible recurrence is 24 reciprocal pairs.**
55 units of 844, floor meeting ceiling exactly, with no cycle longer than 2
anywhere in the proof. Against a null built by stripping reciprocity out,
such a brain cannot help but look exceptional; against one that keeps it,
it does not. Its pairs are also the most balanced here — the weaker
direction carries 82% of the stronger, against about 58% in the adults —
which is what made 1.677 so large and what re-pairing takes away.

## The error bar

| | `wv7` | `wv8` | difference | sign |
|---|---:|---:|---:|---|
| old null | 0.963 | 1.078 | **0.115** | opposite |
| **new null** | **0.698** | **0.728** | **0.030** | same |

Two animals of one genotype and one age, scored by one laboratory with one
method, differed by 0.115 under the old null — and, worse, fell on opposite
sides of it, so even the sign of the comparison was unstable between twins.
Under this null they differ by **0.030** and agree in sign.

**Most of the variation this file reported between isogenic animals was the
rewiring's own reciprocity lottery, not biology.** The measurement is roughly
four times more reproducible than the old null made it look, and the headline
caveat of this document — that two identical worms disagree by more than most
of the effects being measured — is substantially weakened. It is not gone:
0.030 is still a floor, and every difference in this project should still be
quoted against it.

## What it does for the one surviving claim

`WORM_SEXES.md`'s male−hermaphrodite difference falls from +0.380 to +0.204
under the same null. Against the floor measured the same way it goes from
**3.3× to 6.8×** individual variation. The difference shrinks; its
significance nearly doubles, because the floor falls faster than it does.

## What has not been done

`wv2` to `wv6` have not been re-run, so the developmental series under this
null is three points of eight. The trend the series originally reported was
already withdrawn (the thinning control in `threshold/README.md` explains it
as density), and nothing here revives it: 0.838 at birth against 0.698 and
0.728 in the adults is the same direction as before, over three points, with
density still unmatched between them. It should not be read as a
developmental result.

## The trend under the new null, and why it still cannot be read as development

The new column falls with age: 0.838 at birth to 0.698 and 0.728 in the
adults, a spread of **0.140** against an individual-variation floor of 0.030
— 4.7 times it. Taken at face value that is a developmental result, and the
temptation to report it is exactly the one this file has already given in to
once.

It cannot be read that way, and the reason is arithmetic rather than
judgement:

| | Spearman with the new-null ratio |
|---|---:|
| age | **−0.857** |
| connections per cell | **−0.857** |
| **age with connections per cell** | **+1.000** |

**Across these eight brains age and density are perfectly rank-correlated.**
The worm's brain gets denser as it ages, monotonically, with no exceptions in
this series, so no statistic computed on these eight graphs can separate the
two — the correlations are identical because the rankings are identical. And
the direction is the one density alone predicts: `threshold/README.md`
establishes that thinning a connectome *raises* its ratio, so a denser brain
sits lower for that reason before biology is considered at all.

The control that can separate them is density-matching, and under the old
null it was run and the developmental story did not survive it: an adult
brain cut to a newborn's density sat *further* above its null than the
newborn did. **That control has not been re-run under this null.** Until it
is, the column above is eight brains ordered by density that happen also to
be ordered by age, and this file claims nothing developmental from it.
