# Audit findings, 27 November 2026

An adversarial audit of `PAPER.md` and `RECURRENCE_PAPER.md` was run by an
independent agent that was given the files, the tools and the mechanics, but
not our conclusions. Everything below I then re-ran myself. **Nothing here is
relayed on trust.** Neither paper is postable until these are addressed.

## Confirmed: the cross-species trend has four independent problems

`RECURRENCE_PAPER.md` claims irreducible recurrence "increases monotonically
with size" across worm → larva → adult central brain (3.81% → 11.79% →
18.96%). Four things attack that, and they compound.

### 1. The dataset effect is nearly half the biological signal

Restricting our FlyWire ordering to FlyWire's own central brain gives a valid
ordering of that subgraph, hence a ceiling for the same tissue hemibrain
covers:

| | neurons | backward |
|---|---|---|
| FlyWire, super_class = central | 32,383 | **16.27%** (ceiling) |
| FlyWire, central + VP + VC + descending | 42,248 | 15.38% (ceiling) |
| hemibrain, same tissue | 21,737 | **18.96%** (floor) |

A floor of 18.96% against a ceiling of 16.27% for the same tissue in the
same species. The two reconstructions disagree by **at least 2.7 points** —
against a larva-to-hemibrain gap of 5.85 points. Roughly half the "biological"
difference is attributable to reconstruction and segmentation, not biology.

### 2. Threshold sensitivity exceeds the between-species differences

Re-scoring the existing orderings on the same graphs thresholded higher:

| | ≥2 | ≥3 | ≥5 | ≥10 |
|---|---|---|---|---|
| larva | 13.11% | 11.45% | 9.12% | 5.89% |
| hemibrain | 20.87% | 19.64% | 18.31% | 17.07% |

The larva moves 7.2 points across this range, hemibrain only 3.8. The
datasets do not respond alike, so holding the threshold "fixed" at a nominal
synapse count does not make them comparable — it fixes a number, not a
meaning. The larva at ≥3 is already below its own certified ≥2 floor.

**Addendum, 30 November 2026: this is worse for the real/null ratio than for
the raw values, and the paper claimed the reverse.** Rebuilding the nulls at
each threshold rather than re-scoring an existing ordering, one *C. elegans*
brain's ratio runs 0.963 → 1.969 between ≥2 and ≥6 synapses and another runs
1.078 → 2.103 between ≥2 and ≥7, while their raw values only drift down two
or three points (`DEVELOPMENT.md`). A reciprocated pair is a 2-cycle and
survives thinning, while a thinned random graph runs out of cycles
altogether: the ratio is a slow decline divided by a collapse. (The *size* of
a real graph's excess reciprocity over its null, six to eight times, is what
this paragraph originally gave as the reason. It predicts nothing; see the
1 December addendum below.) §4 of `RECURRENCE_PAPER.md`
had argued the ratio was the more robust of the two because the null is
rebuilt from whatever graph the threshold produces. That is withdrawn.

**And it reaches this project's own headline rows.** The same sweep on the
three whole-animal *C. elegans* connectomes (`threshold/README.md`) raises
every ratio and changes what two of them say:

| real/null | ≥2 | ≥3 | ≥5 |
|---|---|---|---|
| White 1986 herm | 0.625 proved below | 0.712 proved below | 1.111 |
| Cook 2019 herm | 0.872 | 0.921 | **1.431 proved above** |
| Cook 2019 male | 1.252 proved above | 1.446 proved above | 2.159 proved above |

The White hermaphrodite is the system `RECURRENCE_PAPER.md` certifies as
below its null, and at ≥5 synapses it is not. So no absolute real/null ratio
in this repository should be read as a property of an animal; each is a
property of a connectome at a stated threshold.

**Addendum, 1 December 2026: the same sweep, pushed further, answers a
question this file has been asking and corrects the mechanism above.**
The *Drosophila* larva was swept to ≥12 synapses, four times as far as the
worms needed, because it starts at 20.01 connections per cell. Two results.

First, the mechanism. The larva carries the largest excess of reciprocated
weight over its nulls of any graph in this project — 12.5 to 15.1 times at
every threshold, against the six to eight of the developmental control —
and its ratio moves the
*least*, +0.17 against +0.49 to +0.91. The excess predicts nothing. What
tracks the movement is the share of a connectome's certified floor that
reciprocal pairs supply unaided: 80–94% in the three worms, 55–76% in the
larva. A floor that is already almost all 2-cycles loses nothing to thinning
while the null collapses. That quantity is also a certificate — reciprocal
pairs are an edge-disjoint packing — and for four of the fourteen graphs it
proves the connectome above its null with no search on the real side at all.

Second, and this one cuts the other way for once. Thinning changes density,
so four connectomes can be set at the same connections per cell. Five graphs
land between 2.38 and 3.06 and their ratios run 0.712, 0.727, 0.846, 1.431
and 2.159 — a threefold spread at one density, twelve times the 0.116 noise
floor. The two density trends also have opposite sign: across systems the
denser sits closer to its null, while thinning any one connectome raises its
ratio. **The cross-system ordering is therefore not a density artefact**, and
`NULLMODEL.md`'s reading that the ratio is ordered by density is withdrawn.
This does not make the ordering biological: the same animal rescored
thirty-three years apart moves 0.296 at a 10% density mismatch, half the
cross-phylum gap, so reconstruction remains the confound this file has been
flagging throughout.

**What survives is the matched difference.** Male minus hermaphrodite, one
study and one cut, is +0.380, +0.525 and +0.728 at ≥2, ≥3 and ≥5 — same sign
throughout and growing. That is the distinction this audit should have been
drawing all along: absolute ratios travel badly between graphs, differences
between graphs built and cut alike travel well.

### 3. Half the worm's weight cannot be in a cycle at all

Weight outside any non-trivial strongly connected component can never be
backward in any ordering, so it dilutes the denominator for free:

| | weight inside an SCC |
|---|---|
| *C. elegans* ≥2 | **49.2%** |
| *C. elegans* ≥1 | 69.9% |
| larva | 95.0% |
| hemibrain | 99.0% |

The worm's 3.81% and hemibrain's 18.96% are fractions of structurally
different denominators. Normalised to in-component weight they read about
7.7%, 12.4% and 19.2% — the direction survives, but "roughly fivefold"
becomes about 2.5-fold.

### 4. "297 cells" includes a pseudo-node for all body-wall muscle

`LegacyBodyWallMuscles` is one node standing for the entire musculature. It
receives 1,399 of 6,875 units — **20.3% of all weight** — and sends nothing,
so it is a pure sink and accounts for most of the non-SCC weight above.
Remove it and the same certified floor of 262 reads **4.78%, not 3.81%**.

The 3.81% is not wrong — it is exact for the graph as defined — but
`RECURRENCE.md` calling it "a theorem about the animal" overstates what the
graph is. It is a theorem about a composite reconstruction that includes a
modelling convenience.

## Confirmed: two problems in the companion paper

### 5. The dopamine and serotonin results are classifier artefacts

`PAPER.md` §2.4 and its abstract report that dopaminergic and serotonergic
connections run backward more than cholinergic ones.

Of the 5,177 Kenyon cells, **5,172 are predicted dopaminergic**. The same
annotation file's measured `known_nt` column says acetylcholine for all
5,177. Those cells carry roughly three-quarters of everything counted as
dopamine weight. The serotonin row is dominated the same way by antennal
lobe local neurons the same column calls cholinergic.

GABA and acetylcholine are unaffected and stand. The hemibrain "replication"
of these rows is not independent — labels are transferred from FlyWire by
cell type, carrying the same errors across.

### 6. A trivial sort reproduces most of the axis

Ordering neurons by out-weight ÷ (in + out), with no optimisation at all,
scores 71.91% forward against our 84.82%, and yet:

| class | optimised | degree-ratio sort |
|---|---|---|
| sensory | 7.9% | 7.2% |
| ascending | 6.9% | 5.2% |
| visual_projection | 78.2% | 79.0% |
| descending | 98.9% | 94.6% |
| motor | 99.8% | 98.7% |
| **central** | **85.5%** | **60.6%** |

So §2.2's "it is the evidence that the order carries information beyond its
objective value" is wrong as written. The axis is largely a consequence of
each neuron's in/out ratio. The optimisation's distinctive contribution is
the central-brain row — placing central after visual projection — plus
tighter rates. The paper needs this baseline, and its claims scoped to what
exceeds it.

## Confirmed: our own bookkeeping

- **The FlyWire bound was time-truncated.** `runs/bound3c.log`: the 3-cycle
  pass stopped "after 108374 of 136648 nodes". `BOUND.md` argues the 5.42
  gap is the relaxation rather than our implementation, on the strength of a
  0.031-point experiment, while our own log shows roughly 1.4 points left on
  the table. A complete packing is running.
- **`certificates/README.md` had three errors** when written: a cycle count
  of 361 for a 342-line file, the wrong ordering named for the 262 proof
  (the right one was gitignored, so the proof could not be reproduced from
  the repo), and a determinism claim generalised from a packing that
  finishes in two seconds. Corrected in d195f7b.
- **`build_worm.py` mislabels motor neurons as muscle.** `role()` tests for
  the substring "muscle" before "motor neuron", against a string that
  includes classifications such as "innervates dorsal muscles". 74 ventral
  cord motor neurons are labelled muscle, so the "muscle 82.5%" row in
  `RECURRENCE_PAPER.md` §3.6 is motor neurons.

## Not yet verified by me

All three are now checked. The glutamate region confound
(glutamate 30.9% backward in the optic lobe against 15.8% in the central
brain, which would make the FlyWire/hemibrain disagreement an optic-lobe
effect rather than a failed replication); the claim that the top-feedback
ranking is a size ranking and that CT1 is not a feedback cell; and a
possible prior result on feedback-arc minimisation in the 297-node worm
network (arXiv:1612.05347) bearing on the priority claim.

**Addendum, 2 December 2026: the male's excess was the null model.**
The degree-preserving null destroys reciprocity — 9.88% of weight down to
2–3% in the worm — while reciprocated pairs, being 2-cycles, supply 55–94%
of every certified floor in this project. A null rebuilt to hold the
reciprocal-pair count and the reciprocated weight exactly fixed
(`rewire.py --keep-reciprocity`) moves the Cook male from **1.25 proved
above** its null to **0.89 proved below** it, and the Cook hermaphrodite from
0.87 to 0.69. Both directions are certified: the male's exhibited ordering
reaches 1,337 backward against a smallest verified null floor of 1,343, the
hermaphrodite's 866 against 1,058. So every connectome in this project is
below its null after all, and §3.3's exception is withdrawn.

Two consequences this file should carry. **First, the sex difference
survives and gets stronger.** Re-running the two isogenic Witvliet adults
under the same null cuts the individual-variation floor from **0.115 to
0.030** — they differed by 0.115 with opposite signs, and now differ by 0.030
on the same side, so most of that error bar was the null's own reciprocity
lottery. The sex difference falls from +0.380 to +0.204 while its floor falls
further, taking it from 3.3× individual variation to **6.8×**. **Second, the
other certified above-null claim also reverses**: the Witvliet newborn goes
from 1.677 proved above to **0.838 proved below**, the largest movement of
any graph, and its certificate explains it — 24 cycles, all of length 2, so
its entire recurrence is reciprocity. **Fourteen graphs have now been re-run
— both Cook sexes, all eight Witvliet brains and the four thresholded worms
reading 1.1 or higher — and all fourteen come out below their nulls,
including every one of the ten this project had certified above.** Nothing in
this repository is above its null any more.

The threshold sweep goes the same way. About **90%** of the movement
`threshold/README.md` reports was the null losing its reciprocity: Cook's
hermaphrodite rose +0.559 from ≥2 to ≥5 and now rises +0.061, the male +0.908
and now +0.087. The effect survives — the male still climbs monotonically —
at a tenth the size. And the section proving four graphs above their nulls
from reciprocal pairs alone is withdrawn outright, since against a null with
the same pairs that comparison is empty.

The new column also falls with age across the eight brains, 0.838 to 0.698,
which is 4.7 times the new floor — and it is not reported as developmental,
because age and connections per cell are rank-correlated at **1.000** in this
series, so nothing computed on it can separate them.
The audit question this raises, and it is the right one: a control that can
reverse the sign of the headline comparison should have been run before the
comparison was published, not after. See `WORM_SEXES.md` and §3.9.

## What survives

- The method: a two-sided certified measurement, with the asymmetry that a
  weak search or weak packing widens the interval but cannot make a false
  claim.
- The *C. elegans* exactness — floor meets ceiling at 262 — as a statement
  about that graph.
- GABA and acetylcholine in §2.4.
- The type-level correlation of §2.7: ρ = 0.615, and 0.611 after controlling
  for type size, so it is not a size effect.
- The six-basin stability result.
- larva < hemibrain, which survives removing the larval periphery.
