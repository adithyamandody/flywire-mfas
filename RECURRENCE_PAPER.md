# Nervous systems are wired less recurrently than their own degree sequences require — and the comparison moves with how the connectome was made, and reverses with how the null is built

**Adithya Mandody**, independent researcher.
Draft, 30 November 2026. Code and data: https://github.com/adithyamandody/flywire-mfas

---

## Abstract

Order the neurons of a connectome however you like and some synaptic weight
still points backward. The minimum over all orderings is a property of the
wiring, not of any algorithm — the share of connectivity that no feedforward
hierarchy can account for. We measure it with certificates on both sides, a
cycle packing below and an exhibited ordering above, in fifteen
nervous-system graphs spanning two phyla; in nine the two bounds meet
exactly, so the quantity is known rather than bracketed, and in the
*Caenorhabditis elegans* hermaphrodite it is 3.81%. We first asked whether it
grows with nervous-system size, and report that **it does not**:
degree-matched random graphs reproduce the whole pattern from density alone.
What survives that control points the opposite way. Against random graphs
carrying its own degree sequence at equal solver effort, **five of the six
whole nervous systems we measured are less irreducibly recurrent than
chance**, by ratios of 0.64 to 0.90, although they carry three to fifty-five
times more weight on reciprocated connections — the structure that most
directly forces backward weight. The sixth, the *C. elegans* male, read 1.25
against that null and was the one system proved *above* chance. **It did not
survive its own control.** A degree-preserving rewiring destroys reciprocity,
and reciprocated pairs are 2-cycles that supply 55–94% of every certified
floor here, so the null was missing the main source of what it was being
compared against. Rebuilt to hold the reciprocal-pair count and the
reciprocated weight exactly fixed, the male reads **0.89 and is proved
*below* its null**, the hermaphrodite falls from 0.87 to 0.69, and **the
exception disappears**: no system we have measured comes out more recurrent
than chance. Both graphs re-run under the stricter null moved *down*, and the
other four were already below, but they have not been re-run and we do not
claim a number for them.
Zhao and Zhou reported this direction for the 297-node *C. elegans* network
in 2016 [16] against a weaker null; we confirm it by weight rather than arc
count, with certificates, and at far larger scale.

**The rest of the paper asks how far that comparison can be trusted, and the
answer is less far than we assumed.** Nine further graphs — one *C. elegans*
brain reconstructed eight times across development [18], plus the 1986
reconstruction of the same volume — put five more nervous systems provably
above their nulls, the newborn at **1.68**, further above than the male was.
Re-run against the stricter null the newborn reads **0.838 and is proved
below** — the largest fall we have measured, and unsurprising once its
certificate is read, since all 24 of its cycles have length 2 and its
recurrence is purely reciprocity. **All eight developmental brains and both
Cook sexes have now been re-measured this way, and every one of them is
proved below its null**, so no system in this paper is more irreducibly
recurrent than chance. Two
of the eight are isogenic adults of the same age: they differ by 0.96 points
of recurrence and **0.116** in the ratio, one above its null and the other
below. That is the first error bar this measurement has had, and two
reconstructions of the same volume differ by twice it. **Most of that error
bar was the null.** Under the reciprocity-preserving null the same two
animals differ by **0.030** and fall on the same side, so the measurement is
about four times more reproducible than the old null made it look. Raising the synapse
threshold is worse again, because thinning costs a null its cycles faster
than it costs a real graph its reciprocity: an adult brain cut to a
newborn's density sits **further** above its null than the newborn does, so
the apparent developmental trend is withdrawn rather than reported, and on
the three whole-animal *C. elegans* connectomes the same sweep **reverses
two** — at five synapses the hermaphrodite we certify as below its null is
not below it, and Cook's is provably above. Irreducible recurrence is a
property of a nervous system; its ratio to chance is a property of a
connectome as reconstructed and thresholded. **One control runs the other
way.** Thinning four connectomes onto a common density leaves their ratios
spanning a factor of three, and the density trend across systems has the
opposite sign to the trend within one, so the ordering behind our headline is
not a density artefact — it is confounded with reconstruction, not with
density. What survives is the matched
difference — male minus hermaphrodite, one study and one cut, is +0.38,
+0.53 and +0.73 at two, three and five synapses, and **+0.204 against the
reciprocity-preserving null**, keeping its sign through every control we have
applied. Measured against the individual-variation floor from the same null,
0.030, that is **6.8 times** the difference between two genetically identical
animals, where the old null made it 3.3 times. The difference shrinks and its
significance nearly doubles, because the floor falls faster than it does.
That, and not any absolute ratio, is what we ask to be read as a result.

---

## 1. Introduction

Theories of consciousness disagree about nearly everything except one
structural commitment: a feedforward sweep is not sufficient. Recurrent
processing theory locates awareness in reentrant signalling [10]; the global
neuronal workspace requires ignition sustained by long-range loops [11];
integrated information theory makes irreducibility to independent parts
definitional [12]. Each asserts that recurrence matters.

The measurement that bears on this has a precedent. Zhao and Zhou [16]
computed near-minimal feedback arc sets for a set of real directed networks,
including the 297-node *C. elegans* network available in 2016, and compared
each against an ensemble in which arc directions were randomised. They found
real networks markedly feedback-scarce: the worm had 70 feedback arcs where
randomisation predicted 405, some 34 standard deviations below chance. **The
qualitative result in §3.3 below is theirs**, and we say so.

Three things have changed since. Whole-brain connectomes now exist at up to
500 times that scale and carry synapse counts, so the question can be asked
by weight rather than by arc count. The feedback arc set can be **bracketed
by certificates** rather than approached heuristically, which turns "nearly
optimal" into "provably within". And a direction-randomised ensemble is a
weak null here, because reversing arcs destroys the degree sequence along
with everything else; a degree-preserving null is the harder test, and the
one we use.

This paper reports that measurement in six whole nervous systems, the result
of subjecting it to the obvious control, and then — in nine further graphs of
one *C. elegans* brain, eight of them a developmental series by one
laboratory — the result of subjecting the control itself to the three
questions a connectomics comparison always has to answer: how much does this
move between two individuals, between two reconstructions of the same tissue,
and with where the synapse threshold is put. It is a companion to work on a
single connectome [14], which established the ordering method on the adult
*Drosophila* brain.

## 2. The measurement

Given a weighted directed graph and an ordering of its nodes, the backward
weight is the total on edges pointing against the order. Minimising it is the
weighted minimum feedback arc set problem, which is NP-hard [7] and normally
approached by greedy heuristics in the lineage of Eades et al. [8]. We do not
solve it; we bracket it.

**Floor.** Assign each directed cycle a value so that the cycles through any
edge never exceed its weight. Every directed cycle contains at least one
backward edge in every ordering, so the packed total is forced backward
always. A packing is a certificate: re-read the graph, check each line is a
real cycle, check no edge is over-used.

**Ceiling.** Any ordering we exhibit achieves some backward rate, and the
minimum cannot exceed it. Also a certificate, checkable by re-scoring.

Failure is one-sided. A weak search or a weak packing widens the interval but
cannot produce a false claim, only a vague one.

## 3. Results

### 3.1 Six nervous systems

All at a threshold of two synapses per connection; §4 shows why that choice
is not innocent.

| nervous system | cells | conns/cell | floor | ceiling |
|---|---|---|---|---|
| *C. elegans* hermaphrodite [5] | 297 | 4.4 | **3.81%** | **3.81%** |
| *C. elegans* hermaphrodite [17] | 344 | 5.8 | 8.52% | 8.64% |
| *C. elegans* male [17] | 318 | 6.2 | 12.19% | 12.26% |
| *D.* larva, whole brain [4] | 2,923 | 20.0 | 11.79% | 13.11% |
| *D.* adult, central brain [3] | 21,737 | 81.2 | 18.96% | 20.87% |
| *D.* adult, whole brain [1] | 136,648 | 41.4 | 13.02% | 15.18% |

Rows one and two are the same animal: the hermaphrodite as reconstructed by
White et al. in 1986 [5] and by Cook et al. in 2019 [17]. They disagree by
more than a factor of two. That is not a discrepancy to be explained away but
a measurement in its own right, and §4 treats it as one. Cook's tables are
used at the synapse-count level (their SI 2), not the headline connectome
matrices, whose weights are EM serial sections rather than synapse counts and
which include connections added by extrapolation where no data existed —
an inferred edge is precisely what a cycle packing would certify as
recurrence.

In *C. elegans* the packing forces exactly 262 units backward and an ordering
achieves exactly 262. The bounds meet: irreducible recurrence in the worm's
chemical connectome is 3.81%, with no residual uncertainty. That certificate
is 97 cycles and can be checked by hand.

### 3.2 The raw numbers track density, not size

Our initial hypothesis was that this quantity grows with nervous-system size.
It does not. The *Drosophila* rows already break it — the adult whole brain is
six times larger than the central brain inside it and reads lower — and across
those four the column that orders them is connections per cell, not cells.

The decisive test is a degree-preserving null. We rewired each connectome by
repeated double-edge swaps, preserving every node's in-degree, out-degree and
out-strength and the multiset of edge weights, asserted by re-reading each
generated file. Measured the same way, with the same solver effort:

| system | conns/cell | real ceiling | null ceiling | nulls |
|---|---|---|---|---|
| worm (White 1986) | 4.4 | 3.81% | 5.93% [5.57–6.31] | 5 |
| worm herm. (Cook 2019) | 5.8 | 8.65% | 9.94% [9.50–10.76] | 5 |
| worm male (Cook 2019) | 6.2 | 12.33% | 9.86% [9.65–10.00] | 5 |
| larva | 20.0 | 13.06% | 19.43% [19.36–19.52] | 5 |
| FlyWire | 41.4 | 15.46% | 19.64% [19.63–19.64] | 2 |
| hemibrain | 81.2 | 20.84% | 23.10% [23.05–23.17] | 3 |

**The nulls reproduce the original pattern from density alone**, including
the non-monotone step that broke the size story: random graphs with
hemibrain's degree sequence are more recurrent than random graphs with
FlyWire's, exactly as the real ones are, though hemibrain is the smaller
brain. Any claim that this quantity scales with nervous-system size is
unsupported by these data, and we withdraw it.

**Density does not survive as a replacement, and the two *C. elegans* rows
from Cook are why.** Across the original four the real values rise with
connections per cell. They do not across six: the Cook male reads 12.33% at
6.2 connections per cell, within a point of the larva's 13.06% at 20.0 and
far above the White hermaphrodite's 3.81% at 4.4, a near neighbour in
density. Its null, 9.86%, sits below the larva's 19.43% as density predicts,
so it is the real value and not the null that refuses to follow.

There is a mundane reading of this that deserves stating, because it also
threatens the four-row version. Cook scored about 50% more connections among
the same cells than White did (§4). Scoring the same tissue harder raises
both its measured density and its measured recurrence at once, so any
correlation between the two across datasets built to different depths is
partly an artefact of how hard each group looked. We report the density
ordering as the best description of the original four and explicitly do not
offer it as a law. §3.8 tests it directly, by thinning four connectomes onto
a common density and comparing them there, and it does not hold: at one
density these ratios span a factor of three, and the trend within a
connectome runs opposite to the trend across them.

### 3.3 At a threshold of two synapses, all six are less recurrent than their own degree sequences

The same table, read down its last two columns, gives the result that does
survive (Figure 1):

| system | real / null | | reciprocity-preserving null (§3.9) |
|---|---|---|---|
| *C. elegans* herm. (White 1986) | **0.64** | proved below | |
| *C. elegans* herm. (Cook 2019) | 0.87 | | **0.69**, proved below |
| larva | **0.67** | | |
| FlyWire | **0.79** | | |
| hemibrain | **0.90** | | |
| ***C. elegans* male (Cook 2019)** | 1.25 | ~~proved above~~ | **0.89**, proved below |

Five of the six are less irreducibly recurrent than random graphs built from
their own degrees, by 10% to 36%. **The sixth read 1.25 and was the one
system certified above chance — and §3.9 withdraws it.** The null in the
middle column is a degree-preserving rewiring, which destroys reciprocated
pairs; those pairs are 2-cycles and supply most of every certified floor
here, so the null was short of the structure the comparison turns on. Held
fixed, it reverses the male. Only the two Cook graphs have been re-run that
way, and both moved down; the other four were already below their nulls and
the same mechanism predicts they would move down too, but that is a
prediction and not a measurement. The middle column is
kept because the rest of this section, and §3.4 and §3.8, are computed
against that null and are internally consistent with it; the last column is
what the stricter null says wherever we have run it.

**Read the threshold in the heading as part of the claim.** §4 reports the
same three whole-animal *C. elegans* graphs re-measured at ≥3 and ≥5
synapses, nulls rebuilt each time: every ratio rises, and at ≥5 the White
hermaphrodite is no longer below its null and Cook's is provably above it.
The table below is what these six connectomes do when every one is cut at two
synapses, which is the convention the FlyWire challenge graph fixes and the
only basis on which they have ever been compared. It is not what the animals
do. The comparison that does survive re-thresholding is the matched one —
male against hermaphrodite, same study, same cut — which keeps its sign and
grows at every threshold tried.

The male mattered more than a sixth data point because of what it was not,
and the list is worth keeping because every item on it held. It is not a
density effect: the two sexes' null ceilings are 9.86% and 9.89%,
indistinguishable, while their real values are 12.33% and 8.65%. It is not
a coarse-graining artefact, the one way we already knew this ratio can be
driven above 1 — aggregating the larva to 93 clusters flips it from 0.67 to
1.21 — because the male graph is at cell level like every other row. And it
is not confined to male-specific circuitry: restricted to the 210 cells the
two sexes share, the male is still above its null at 1.22 and the
hermaphrodite still at its own, 1.01. **None of those was the explanation.**
The explanation was the null itself, and it took a seventh control to find
it (§3.9). What all three of these tests did establish — that the *difference*
between the sexes is not density, not coarse-graining and not tail-specific
circuitry — is untouched, and that difference is what §3.9 leaves standing.

What does reverse under that restriction is the raw comparison. Whole-animal
the male carries half again the hermaphrodite's irreducible recurrence
(12.19% against 8.52%); on shared cells the hermaphrodite is the higher of
the two (10.52% against 8.16%). The whole-animal gap is male-specific
wiring — 40.5% of the male's scored chemical synapses lie in its tail — and
any reading of the raw numbers as "the male is the more recurrent sex" does
not survive the control.

The Cook rows come from a re-run of the whole pipeline. Applied to the White
hermaphrodite it returns 0.63 against the 0.64 reported here, and reproduces
its reciprocated-weight figure of 9.9% exactly, so the two sets of numbers
are comparable.

**This direction is not new.** It is Zhao and Zhou's feedback scarcity [16],
found in 2016 on the *C. elegans* network of the day. What is new is how
hard the test is. Their null randomised arc directions, which destroys the
degree sequence; ours preserves every node's in-degree, out-degree and
out-strength, so each null graph is a close relative of the real one. Their
effect is correspondingly larger — 70 feedback arcs against 405 — and ours
smaller but much harder to explain away. We also measure weight rather than
arc count, and the result holds on three connectomes that did not exist when
they wrote.

### 3.4 One brain, nine times: a developmental series and an error bar

Every row of §3.1 is a single measurement of a single connectome, and none of
them has an error bar, because until now there was nothing to put one on.
Witvliet et al. [18] reconstructed the *C. elegans* brain **eight times** —
the same volume in eight isogenic animals from 0 to 50 hours after birth, one
laboratory, one method — and the same distribution carries White's adult head
of that volume, reconstructed in 1986. These are brains and not whole
animals, so the percentages below belong to this table and not beside §3.1's.

| | age | cells | conns/cell | real | null ceiling | real/null | |
|---|---|---:|---:|---:|---|---:|---|
| Witvliet 1 | ~0 h | 149 | 2.17 | 6.517% | 3.886% [3.55–4.27] | **1.677** | proved above |
| Witvliet 2 | ~5 h | 168 | 2.68 | 6.324% | 4.897% [4.49–5.51] | **1.291** | proved above |
| Witvliet 3 | ~8 h | 176 | 2.87 | 6.786% | 5.071% [4.50–5.55] | **1.338** | proved above |
| Witvliet 4 | ~16 h | 184 | 3.27 | 8.159% | 5.778% [4.86–6.87] | **1.412** | proved above |
| Witvliet 5 | ~23 h | 198 | 3.96 | 7.177% | 6.178% [5.43–6.97] | **1.162** | proved above |
| Witvliet 6 | ~27 h | 209 | 4.18 | 6.439% | 6.171% [5.52–6.89] | 1.043 | |
| Witvliet 7 | ~50 h | 216 | 5.68 | 7.611% | 7.906% [7.27–8.40] | 0.963 | |
| Witvliet 8 | ~50 h | 215 | 5.82 | 8.570% | 7.948% [7.29–8.78] | 1.078 | |
| White 1986 | adult | 212 | 4.33 | 3.788% | 4.932% [3.97–5.62] | 0.768 | |

Eight of the nine are **exact**: the packing forces precisely what an
ordering achieves, so those rows carry no residual uncertainty at all. Only
Witvliet 7 is bracketed, by three units of weight out of 6,491.

**Two of these animals are the same experiment run twice.** Datasets 7 and 8
are isogenic adults of the same age, the same volume, the same study.
Everything that could be held fixed was held fixed, and they differ by
**0.96 points of irreducible recurrence and 0.116 in the ratio** — with one
above its null and the other below. That is the first error bar this project
has, and §4 quotes every difference in this paper against it. Two animals
give a range rather than a standard deviation; it is nonetheless measured
rather than argued, and one effect §4 had been treating as a firm limit —
the 0.15 the hermaphrodite's ratio moves between its two reconstructions —
turns out to be only 1.3 times it, which is not firm enough to carry the
weight that draft put on it.

**Five of these brains are proved above their nulls**, by the same shortcut
that settles the male in §3.6: the certified floor exceeds the backward
weight of an ordering we exhibit for every one of that graph's nulls. For
these five the ensemble was quadrupled to twenty rewirings, since a proof of
this kind is against the ensemble drawn and its worst case grows with its
size. All five survive, and every margin shrinks: 2.25 to 1.54 points in the
newborn, 0.21 to 0.15 at 23 hours. Because rewiring preserves total weight,
both sides share a denominator and the margins can be given in raw units —
55 against 42 in the newborn, 243 against 238 at 23 hours, which is five
units of weight. The ratios do not move: recomputing each null mean over all
twenty changes them by at most 0.028. The newborn's 1.677 is the most extreme
value among the connectomes as published, in either direction, and its
certificate is 24 cycles — small enough to check by hand.

**The ratio falls as the animal matures**, from 1.677 at birth to 1.043,
0.963 and 1.078 in the adults; Spearman correlation with age is −0.862. We
do not report that as a developmental result, for the reason that has already
cost this paper two claims. The brain also gets denser as it ages, the ratio
falls against connections per cell at Spearman −0.833, and age and density
are themselves correlated at Spearman **+0.994** across these eight animals.
In this series *older* and *denser* are very nearly the same variable, and no
correlation over eight points can separate them.

So we ran the control. Each adult was re-measured at raised synapse
thresholds, putting it at the density of a younger brain, with its nulls
rebuilt from the thinned graph and the same solver budget throughout.
Thinning is not a model of growing up — it keeps an adult's strongest
connections rather than the ones it had not yet grown — but it answers the
question actually at issue: is a graph of that density, from this
reconstruction, above its null?

| young brain, as published | adult thinned to that density | difference |
|---|---|---:|
| Witvliet 1, 2.17 conns/cell, **1.677** | adult 7 at ≥6 synapses, 2.14, **1.969** | −0.29 |
| Witvliet 2, 2.68, 1.291 | adult 7 at ≥5, 2.62, 1.454 | −0.16 |
| Witvliet 3, 2.87, 1.338 | adult 8 at ≥5, 2.78, 1.752 | −0.41 |
| Witvliet 4, 3.27, 1.412 | adult 8 at ≥4, 3.26, 1.507 | −0.10 |
| Witvliet 5, 3.96, 1.162 | adult 7 at ≥3, 3.98, 1.141 | +0.02 |
| Witvliet 6, 4.18, 1.043 | adult 8 at ≥3, 4.10, 1.308 | −0.27 |

In five of the six pairs (Figure 2) the thinned adult sits **above** the
young brain of the same density; in the sixth the two differ by 0.02, far
inside the 0.116 individual-variation floor. All ten thinned graphs are proved above their
nulls, and the sparsest two reach 1.969 and 2.103 — higher than the newborn.
**An adult brain cut down to a newborn's density is further above its null
than the newborn is**, so nothing in the age trend requires an immature
nervous system. The developmental reading is withdrawn; the series is
reported as a measurement of how far this ratio moves, not of maturation.

**That costs more than this section.** Adult 8's ratio runs 1.078, 1.308,
1.507, 1.752, 1.699 and 2.103 as the threshold rises from two synapses to
seven; adult 7's runs 0.963 to 1.969. An earlier draft of §4 asserted that
the real/null comparison is more robust to the synapse threshold than the raw
values are, because the null is rebuilt from whatever graph the threshold
produces. **That is false.** Thinning a graph collapses its null's recurrence
far faster than its own — a reciprocated pair is a 2-cycle and survives
thinning, where a sparse random graph runs out of cycles altogether — and
the ratio climbs steeply. We withdraw the claim in §4, and the ratio is
reported throughout as a property of a graph as reconstructed and
thresholded, not of a nervous system. How far it climbs is set by how much
of a connectome's floor is reciprocity in the first place, which §3.8
measures and which differs between connectomes by nearly a factor of two.

The last row of this section's first table is a third kind of control.
NemaNode's White adult and Witvliet's two adults are reconstructions of the
same part of the same animal
thirty-three years apart, and they share 210 cells of 212 and 215, so unlike
§4's White/Cook comparison they need no restriction at all. Witvliet scored
31% and 34% more connections per cell and irreducible recurrence slightly
more than doubled, 3.788% against 7.611% and 8.570%. The ratio moved 0.25 from the
mean of the two adults — more than twice the difference between those adults
themselves. It also rules out any simple density story in the other
direction: at 4.33 connections per cell the White adult is sparser than
Witvliet 6 and denser than Witvliet 5, both of which sit far above it, so
sparseness alone does not raise this ratio.

### 3.5 And it holds against the reciprocity they carry

This is not a consequence of real brains having less of the structure that
forces backward weight. They have far more of it. Weight on reciprocated
connections, real against null:

| system | real | nulls |
|---|---|---|
| *C. elegans* herm. (White 1986) | 9.9% | 2.1–3.6% |
| *C. elegans* herm. (Cook 2019) | 22.5% | 2.8–4.2% |
| *C. elegans* male (Cook 2019) | 31.5% | 3.9–4.6% |
| larva | 20.6% | 1.5–1.7% |
| FlyWire | 24.9% | 0.45% |
| hemibrain | 41.9% | 1.7–1.8% |

A reciprocated pair is a 2-cycle and forces backward weight directly. The
five systems below their nulls carry three to fifty-five times more of it and
still finish with less irreducible recurrence. Whatever arrangement achieves
that has to overcome the reciprocity rather than avoid it.

The male is the informative case among the six. It carries the most
reciprocated weight of any *C. elegans* graph here, 31.5%, and it is the one
of the six that does **not** finish below its null. Read together, the five
below-null systems look like brains that carry heavy reciprocity and arrange
it so a hierarchy can still absorb it; the male looks like one that does not.
We report the pattern and do not claim to explain it.

The excess is not what separates them, though, because the nine graphs of
§3.4 carry the same excess and mostly finish above their nulls: 15.2% to
23.8% real against 1.0% to 4.6% in their nulls, four to fifteen times. It
survives thinning too — a real graph holds six to eight times its nulls'
reciprocated weight at every density tested in §3.4's control, and the larva
holds twelve to fifteen times its nulls' at every threshold in §3.8. The
null runs out of cycles as it is thinned and the real graph does not.

The size of that excess decides nothing, however, and an earlier draft of
this paper offered it as the mechanism behind §3.4's threshold effect. The
larva carries the largest excess of any graph here and its ratio moves the
least of any. What tracks the movement is the share of the certified floor
that reciprocal pairs supply by themselves — 80 to 94% in every *C. elegans*
graph and 55 to 76% in the larva — which §3.8 reports.

### 3.6 How much of this is proved

Most of the real-against-null comparisons in this paper are now settled by
certificates on both sides, and they point in both directions. The shortcut
is the same each time: a certified floor is a lower bound on every ordering
of the real graph, an exhibited ordering is an upper bound for a null, and
when the one clears the other no assumption about solver effort enters.

For the White hermaphrodite, every null's floor (4.64–5.24%) exceeds the
worm's exact ceiling of 3.81%, so no ordering of any null can be as
feedforward as the real worm.

For the Cook male the shortcut fires in the other direction: its certified
floor of 12.171% exceeds 10.001%, the backward weight of an ordering we
exhibit for the worst of its five nulls. Every ordering of the male
connectome is therefore more recurrent than the best we found for any of its
nulls. The same holds on shared cells alone, floor 8.156% against 7.501%.
Both sides of each statement are certificates, so neither depends on how hard
the solver was run.

§3.4 adds fifteen more, all in the male's direction: five of the eight
developing brains, against twenty nulls each rather than five, and all ten
thinned graphs of the matched-density control. In the control's ten, floor
meets ceiling in every case, so those real values are exact rather than
bracketed and the ratios cannot be artefacts of a weak search on the real
side.

§3.8 adds a cheaper proof of the same shape. A set of distinct reciprocated
pairs is already a valid cycle packing — the pairs are edge-disjoint — so the
weight it forces backward is a floor obtained with no search at all, and
divided by an exhibited null ordering it certifies a lower bound on the
ratio. That bound alone exceeds 1 for the Cook male at two, three and five
synapses and for Cook's hermaphrodite at five: four graphs proved above their
nulls by their reciprocated pairs and nothing else. It is loose wherever a
connectome's floor is not mostly reciprocity, so failing it is not evidence
of the opposite.

**A proof of this kind is against the ensemble actually drawn.** Its worst
case grows with the ensemble, which is why the five developing brains were
re-run at twenty nulls; all five survived and every margin shrank, two of
them to three and five units of weight (§3.4). Nothing here claims a real
floor exceeds the ceiling of every rewiring that exists, only of every
rewiring we drew and solved. A referee who wants more should ask for a larger
ensemble, which is cheap on graphs this size, rather than for a stronger
claim.

For the four remaining systems of §3.1 the comparison is between ceilings at
equal solver effort — the same initialiser, search and time budget on real
and null alike.
That is an estimate, not a proof. It would be wrong only if the solver were
systematically several points worse on random graphs than on real ones;
replicate spread is 0.16 points or less outside the worm, and the runs were
near-flat at their budgets. The floor shortcut is unavailable here because
rewiring destroys reciprocity (§3.5), and cycle packing is a weak certificate
on a graph with few 2-cycles.

### 3.7 The orderings recover each animal's axis

Computed from wiring alone; the class labels used to read the result off are
published annotations [2,5] and were never available to the solver. Median
positions:

| | first | middle | last |
|---|---|---|---|
| *C. elegans* | sensory 27.0% | interneuron 51.7% | motor 76.4%, body-wall muscle 100% |
| *D.* larva | sensory 8.5% | PN 27.1%, Kenyon 38.6% | descending 94.4% |
| *D.* adult | sensory 7.9% | optic 47.0%, central 85.5% | motor 99.8% |

In the adult this is stable across independent solutions: six orderings built
from different starting layouts, disagreeing about 2.4% of the graph's
weight, place sensory at 7.8 ± 0.1% and motor at 99.8 ± 0.1% [14].

We note what this does *not* show. An ordering by each neuron's out-share of
its own weight, with no optimisation at all, recovers most of this axis [14].
The axis confirms the orderings are not nonsense; it is not evidence that the
optimisation found something a simpler statistic could not.

### 3.8 Density sets this ratio within a connectome and not between connectomes

§3.4 and the sweep in §4 below show that raising the synapse threshold moves
the real/null ratio a long way. Raising a threshold also lowers a graph's
density, which turns the sweep into something it was not designed to be: a
way of putting two connectomes at the same connections per cell and asking
whether they then agree. We swept the larva to ≥12 synapses for that purpose,
far past the ≥5 the worms needed, because it starts at 20.01 connections per
cell and the worms start near 5. Fourteen real graphs across four
connectomes, five rebuilt nulls each, parity within every row
(`threshold/README.md`).

**Within a connectome, thinning raises the ratio.** White's hermaphrodite
runs 0.625 → 0.712 → 1.111 as it goes from 4.44 to 1.89 connections per
cell; Cook's hermaphrodite 0.872 → 1.431, the male 1.252 → 2.159, the larva
0.675 → 0.846. The larva is the slow one: across the three thresholds the
worms were swept at it moves −0.053, inside the 0.116 floor of §3.4 and best
read as flat, and it turns upward only below about 3 connections per cell,
rising +0.224 from its minimum.

**Across connectomes at one density, the ratio is unordered** (Figure 3).
Five of the fourteen graphs fall between 2.38 and 3.06 connections per cell. Their ratios
run 0.712, 0.727, 0.846, 1.431 and 2.159 — a threefold spread at a single
density, twelve times the individual-variation floor. Three pairs match
within 5%:

| | conns/cell | ratio | | conns/cell | ratio | difference |
|---|---:|---:|---|---:|---:|---:|
| larva ≥10 | 3.06 | 0.727 | White herm ≥3 | 3.05 | 0.712 | +0.015 |
| larva ≥12 | 2.44 | 0.846 | Cook herm ≥5 | 2.38 | **1.431** | **+0.585** |
| White herm ≥2 | 4.44 | 0.625 | Cook male ≥3 | 4.34 | **1.446** | **+0.821** |

One pair agrees to a tenth of the noise floor and two differ by five and
seven times it.

**The two density trends have opposite sign, which is the point.** Across the
four original systems of §3.2 the ratio rises with density — 0.64, 0.67,
0.79, 0.90 at 4.4, 20.0, 41.4 and 81.2 connections per cell — so the denser
system sits closer to its null. Within a connectome the sweep runs the other
way: make a graph sparser and its ratio rises, in all four here. No single
density mechanism produces both. **The cross-system ordering of §3.3 is
therefore not a density artefact**, which is the one thing the sweeps have
returned that supports rather than narrows this paper's claims.

What sets the size of the within-connectome move is how much of a graph's
certified floor is reciprocity to begin with. A set of distinct reciprocated
pairs is a valid cycle packing with no search behind it, since the pairs are
edge-disjoint, and it supplies 84%, 85% and 87% of the floor in the three
*C. elegans* whole animals at ≥2 against 55% in the larva. A connectome whose
floor is already almost all 2-cycles loses almost nothing to thinning while
its null collapses; the larva holds nearly half its floor in longer cycles,
which die with the null's, and it moves only once thinning has driven its own
share from 55% to 76%. The *excess* of reciprocated weight over the null —
the quantity an earlier draft of §3.4 offered as the mechanism — predicts
nothing: the larva's is the largest in the paper at 12.5 to 15.1 times, and
the larva moves least.

That packing is also a certificate. Reciprocal pairs give a proved lower
bound on the real graph and an exhibited null ordering a proved upper bound
on the null, so their quotient is a certified lower bound on the ratio that
uses no solver on the real side at all. It exceeds 1 for the Cook male at
every threshold (1.062, 1.120, 1.788) and for the Cook hermaphrodite at ≥5
(1.088). **Four of these fourteen graphs are provably above their nulls on
the strength of their reciprocated pairs and nothing else.**

Three limits. No larva graph in the sweep is proved in either direction; the
≥12 bracket is 0.699 … 1.422 and straddles 1, so the middle row of the table
above rests on equal-effort ceilings rather than certificates. The larva at
≥12 retains 1,911 of 2,923 cells, 65%, where the worms retain 84–89% at ≥5.
And species is confounded with reconstruction in every pair, as everywhere in
this paper: the same animal rescored thirty-three years apart moves 0.296 at
a 10% density mismatch, half the cross-phylum difference in the middle row.
Removing density as the explanation of §3.3 does not install biology in its
place.

### 3.9 A null that keeps reciprocity reverses the one system we certified above chance

Every ratio above compares a connectome with a degree-preserving rewiring.
That rewiring destroys reciprocity: weight on reciprocated connections falls
from 9.88% to 2–3% in the worm, from 41.94% to 1.7% in hemibrain. A
reciprocated pair **is** a 2-cycle, and §3.8 measured that reciprocal pairs
supply 55% to 94% of every certified floor in this paper. The null was
therefore missing the main source of the quantity it was standing in for, and
"real against null" was at risk of reporting reciprocity under the name of
recurrence.

We rebuilt it. `rewire.py --keep-reciprocity` swaps unreciprocated
connections among themselves, rejecting any swap that would create a pair,
and re-pairs reciprocal pairs among themselves — {a,b} and {c,e} become
{a,e} and {c,b}, each of the four connections keeping its own source and
weight. In-degree, out-degree, out-strength, the weight multiset, the
reciprocal-pair count and the total reciprocated weight are all preserved
exactly, and the writer asserts every one of them on the file it has just
written. Five nulls per graph, real and null through one pipeline at one
budget, every packing re-verified: 0 lines that are not cycles, 0 connections
used beyond their weight.

| | old null | **reciprocity-preserving null** |
|---|---:|---:|
| *C. elegans* male | **1.25**, proved above | **0.89**, proved below |
| *C. elegans* hermaphrodite | 0.87 | **0.69**, proved below |
| male − hermaphrodite | +0.380 | **+0.204** |

Both proofs are two-sided. The male's exhibited ordering reaches 12.245% of
weight backward while every null's verified packing forces at least 12.300%;
the hermaphrodite reaches 8.636% against a smallest null floor of 10.550%.
The male's margin is 6 units of weight and the hermaphrodite's is 192, so one
is thin and the other is not, but neither rests on an assumption about search
effort.

**The male is proved below its null, having been proved above it.** The
direction of that comparison is decided by the null model and not by the
connectome, and §3.3's exception is withdrawn.

**What the reversal is made of.** Not a collapse of reciprocity's
importance — the opposite. On the reciprocal pairs alone, which form a valid
packing needing no search, the male is *above* its null:

| | 2-cycle weight | mean balance within a pair |
|---|---:|---:|
| real male | **10.615%** | **0.607** |
| its five nulls | 8.45–9.09% | 0.501–0.540 |

Where a→b and b→a both exist in the male, the weaker direction carries 61%
of the stronger, against 52% when the same connections are re-paired at
random. A pair forces min(w_ab, w_ba) backward, so that **symmetry of
strength** converts directly into certified recurrence, and on this measure
alone the male exceeds its null by a factor of 1.22. It loses on everything
else: with reciprocity identical, the null's packing still contains 174
cycles of length 4–6 against the male's 38, and reciprocal pairs make up 87%
of the male's floor against 69% of its nulls'. **The male's irreducible
recurrence is almost entirely local** — strong, balanced, two-neuron loops
and little beyond them — while a random graph handed the same reciprocity
budget spends the remainder on long-range loops the animal does not have.

That is a sharper claim than the one it replaces and it agrees with the rest
of this paper: nervous systems are locally recurrent and globally less
recurrent than chance. The male looked like the counterexample; the null was
the exception.

### The same null applied to the developmental series, and a much smaller error bar

The two isogenic ~50 h adults of §3.4 set every error bar in this paper, and
the newborn was the furthest above its null of any graph we had. All three
were re-run under the reciprocity-preserving null at the series' own budgets
(`bound3c 30 6`, `solve` 20 s), packings verified as before.

| | old null | **reciprocity-preserving null** | |
|---|---:|---:|---|
| Witvliet 1, newborn (~0 h) | **1.677**, proved above | **0.838** | proved below |
| Witvliet 7, adult (~50 h) | 0.963 | **0.698** | proved below |
| Witvliet 8, adult (~50 h) | **1.078**, proved above | **0.728** | proved below |

**The newborn falls furthest of anything we have measured, by 0.839.** Its
committed certificate explains why: 24 cycles, every one of length 2. The
newborn's entire irreducible recurrence — 55 units of 844, floor meeting
ceiling exactly — *is* its reciprocal pairs and nothing else. Against a null
with no reciprocity that is guaranteed to look exceptional; against one that
keeps it, it is not. Five graphs have now been tested this way and **all five
are proved below their nulls**, including both that were proved above before.

**And the error bar shrinks by a factor of four.** The two isogenic adults —
same age, same genotype, same laboratory, same method — differed by **0.115**
under the old null, with one above its null and the other below, which was
the most troubling number in this paper. Under the reciprocity-preserving
null they differ by **0.030** and sit on the same side:

| | adult 7 | adult 8 | difference | sign |
|---|---:|---:|---:|---|
| old null | 0.963 | 1.078 | **0.115** | opposite |
| new null | 0.698 | 0.728 | **0.030** | same |

So the old null was not merely shifting this measurement, it was adding noise
to it: most of what looked like variation between two genetically identical
animals was the rewiring's own reciprocity lottery. **The quantity is about
four times more reproducible than we reported.**

That gives the matched sex difference its scale back, and a better one:

| | sex difference | individual-variation floor | ratio |
|---|---:|---:|---:|
| old null | +0.380 | 0.115 | 3.3× |
| **new null** | **+0.204** | **0.030** | **6.8×** |

The difference loses nearly half its size and nearly doubles in significance,
because the floor it is measured against falls faster than it does. This is
the one result in this paper that a control has strengthened rather than
narrowed.

**The whole developmental series, and a trend we do not report.** All eight
Witvliet brains have now been re-run. Every one is proved below its null, the
six previously certified above it included:

| age | ~0 h | ~5 h | ~8 h | ~16 h | ~23 h | ~27 h | ~50 h | ~50 h |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| old null | 1.677 | 1.291 | 1.338 | 1.412 | 1.162 | 1.043 | 0.963 | 1.078 |
| **new null** | **0.838** | **0.798** | **0.791** | **0.828** | **0.761** | **0.713** | **0.698** | **0.728** |

The new row falls with age, by 0.140 against a 0.030 floor. We do not report
that as a developmental result, for the same reason §3.4's original trend was
withdrawn: **across these eight brains age and connections per cell are
rank-correlated at 1.000**, so nothing computed on this series can separate
them, and the direction is the one density alone predicts, since thinning
raises this ratio (§3.8). Density-matching is the control that separates
them; under the old null it reversed the trend, and it has not been re-run
under this one.

**The thresholded graphs, and nine tenths of the threshold effect.** The
four rows of §3.4 and §3.8 reading 1.1 or higher were re-run at the sweep's
own budget. All four fall below 1 — White ≥5 from 1.111 to **0.769** and Cook
hermaphrodite ≥5 from 1.431 to **0.751**, both proved below; Cook male ≥3
from 1.446 to **0.919** and ≥5 from 2.159 to **0.980**, below chance but with
brackets that do not settle the direction. **No graph in this paper is above
its null any more.**

The threshold effect itself largely goes with them. Cook's hermaphrodite rose
+0.559 from ≥2 to ≥5 under the old null and rises **+0.061** under this one;
the male rose +0.908 and now rises **+0.087**. **About 90% of the movement was
the null losing its reciprocity**, not the real graph gaining anything. The
effect is not gone — the male still climbs monotonically, 0.893 → 0.919 →
0.980, and against the 0.030 floor those residual rises are 2.0× and 2.9× —
but it is a tenth of the size §3.4 reports, and §4's warning about
thresholding should be read at that scale.

This also withdraws one argument outright. §3.6 proves four graphs above
their nulls from reciprocal pairs alone, by comparing a packing of those
pairs against the nulls' exhibited ceilings. Against a null holding the same
pairs that comparison is empty, and those four certified bounds — 1.062,
1.088, 1.120, 1.788 — are properties of the old null rather than of the
animals. The underlying quantity, the share of a certified floor that
reciprocal pairs supply unaided, remains sound and is what explains the
threshold effect; it is simply not evidence of exceeding chance.

**Scope.** Fourteen graphs have been re-run: both Cook sexes, all eight
developmental brains and four thresholded worms. Every above-null result in
this paper has been tested and every one has reversed. The 0.15 reconstruction
shift of §4 has not been re-measured, so the White/Cook comparison still lacks
a validated scale even though the sex comparison now has one, and the larva
sweep has not been re-run (no row of it is above its null).

## 4. Limitations

- **The null model decides the sign, and ours was missing reciprocity.**
  §3.9 is the sharpest limit in this paper. A degree-preserving rewiring
  strips out the reciprocated pairs that supply 55–94% of every certified
  floor here, and holding them fixed moves the *C. elegans* male from 1.25
  proved above its null to 0.89 proved below — a swing of 0.36, three times
  the old individual-variation floor, from changing the null alone. Fourteen
  graphs have been re-run and all fourteen come out below, every one of the
  ten previously certified above it included, so no result in this paper is
  above chance. The same null also removes about 90% of §3.4's threshold
  effect, which was mostly the rewiring losing reciprocity rather than the
  thinned connectome keeping it. The ratio's *sign* is a property of the null
  model as much as of the animal. The same control cuts the
  individual-variation floor from 0.115 to 0.030, so it also makes this
  measurement considerably more precise than we had reported.
- **Dataset effects are nearly half the between-system differences.**
  Restricting our FlyWire ordering to FlyWire's own central brain gives a
  16.27% ceiling for the tissue where hemibrain certifies an 18.96% floor.
  Two reconstructions of the same tissue in the same species disagree by at
  least 2.7 points. Any cross-system difference smaller than about 3 points
  should be treated as indistinguishable from reconstruction method.
- **Two genetically identical animals set the floor under every difference
  in this paper.** The
  two ~50 h adults of §3.4 are isogenic, the same age, the same volume, one
  laboratory, one method, one study. They read 7.61% and 8.57% — **0.96
  points** — and 0.963 and 1.078 against their nulls, a difference of
  **0.116**. One of the two is above its null and the other below, so even
  the *sign* of this paper's central comparison is not stable between two
  worms that differ by nothing anyone can name. Two animals give a range and
  not a standard deviation, but it is a measured floor rather than an argued
  one, and every difference below is quoted against it.
- **The same animal, rescored, moves this measure about as far as one animal
  differs from another.** Restricted to the 273 cells both reconstructions
  contain, the *C. elegans* hermaphrodite reads 4.79% in White et al. [5] and
  9.83% in Cook et al. [17]: Cook scored about 50% more connections among the
  same cells, and irreducible recurrence followed. The real/null ratio moves
  correspondingly, 0.78 to 0.93 — a shift of 0.15, which is 1.3 times the
  individual-variation floor above. An earlier draft of this paper offered
  that shift as the sharpest limit on reading any single ratio; it is not,
  and the claim is withdrawn. Measured against the same floor, the sex
  difference on shared cells (0.21) is 1.8 times individual variation and the
  whole-animal sex difference (0.38) is 3.3 times it. The whole-animal sex
  comparison therefore survives this control comfortably and the shared-cell
  one only marginally. Both survive at all only because the two sexes come
  from one laboratory, one method and one study; the male has been
  reconstructed once, ever, so what §3.6 proves is a statement about this
  male connectome against its own nulls, not about males.
- **The two reconstructions of the adult head move it further still.**
  NemaNode's White adult and Witvliet's two adults cover the same volume and
  share 210 cells of 212 and 215, so they need no restriction to compare.
  They read 0.768 against 0.963 and 1.078 — 0.25 from the mean of the two,
  more than twice the difference between those two adults. Reconstruction
  moves this ratio more than individuals do.
- **Restricted graphs are comparable only with each other.** Cutting a
  connectome down to a shared cell set changes its denominator and its
  density, so the 4.79%, 9.83%, 10.52% and 8.16% figures above belong with
  their own counterparts and never beside a whole-animal number.
- **The threshold is not a neutral choice.** Re-scoring at higher synapse
  thresholds, the larva runs 13.11% → 5.89% between ≥2 and ≥10 while
  hemibrain runs 20.87% → 17.07%. The datasets do not respond alike, so
  fixing a nominal synapse count fixes a number rather than a meaning. **The
  real/null ratio is worse, not better.** An earlier draft argued the ratio
  was the more robust of the two, because the null is rebuilt from whatever
  graph the threshold produces; §3.4 shows it is not. Raising the threshold
  from two synapses to seven moves one *C. elegans* brain from 0.963 to
  1.969 and another from 1.078 to 2.103, far further than the raw values
  move, because a thinned random graph loses its cycles faster than a thinned
  real one loses its reciprocity. Every ratio in this paper is therefore a
  property of a graph as reconstructed and thresholded. Matching density does
  not repair it: §3.8 puts five of these graphs inside one narrow band of
  connections per cell and their ratios still span a factor of three.
  Comparing two of them is safe only where reconstruction and threshold are
  matched, which is true of the two Cook sexes and of no other pair here.
- **The same sweep on this paper's own whole-animal rows reverses two of
  them.** Rebuilding the nulls at each threshold rather than re-scoring an
  existing ordering, the three whole-animal *C. elegans* connectomes give:

  | real/null | ≥2 | ≥3 | ≥5 |
  |---|---:|---:|---:|
  | White 1986 hermaphrodite | **0.625** proved below | **0.712** proved below | 1.111 |
  | Cook 2019 hermaphrodite | 0.872 | 0.921 | **1.431** proved above |
  | Cook 2019 male | **1.252** proved above | **1.446** proved above | **2.159** proved above |

  Each of those nine graphs got its own five nulls and its own solve, so
  every column is made the same way; the ≥2 column is that sweep's baseline
  and not the published figure, which is why the White hermaphrodite reads
  0.625 here against 0.64 in §3.3. The difference is the null draw and the
  equal-effort re-solve, 0.02 in all, and it corrects nothing.

  Every row rises, by 0.49 to 0.91. The White hermaphrodite — the system §3.6
  certifies as *below* its null — is no longer below it at ≥5 synapses; its
  nulls there span 1.04–2.38%, so 1.111 is not a reversal so much as the
  disappearance of the result. Cook's hermaphrodite does reverse outright,
  from 0.872 to a **proved** 1.431. **The headline of this paper is therefore
  a statement at a threshold of two synapses and not a statement about these
  animals**, and we say so in §3.3 rather than in a footnote.
- **What does survive the sweep is the matched comparison.** The male minus
  the hermaphrodite, both from one study and both thresholded alike, is
  +0.380 at ≥2, +0.525 at ≥3 and +0.728 at ≥5 — same sign at every threshold,
  and growing. That is the pattern to take from §3.4 and this bullet
  together: absolute ratios are properties of a thresholded reconstruction
  and travel badly, while a difference between two graphs built and cut the
  same way travels well. The sex result is reported because it is of the
  second kind.

- **The denominators differ structurally.** Weight outside any strongly
  connected component can never be backward. That is 50.8% of the worm, 5.0%
  of the larva and 1.0% of hemibrain, so the raw percentages are fractions of
  very different things.
- **"297 cells" is not 297 neurons.** The *C. elegans* source lumps the
  entire musculature into one node, which receives 20.3% of all weight as a
  pure sink. Removing it, the same certified floor of 262 reads 4.78% rather
  than 3.81%. The 3.81% is exact for the graph as defined; the graph includes
  a modelling convenience.
- **Six whole systems, three *Drosophila* and three *C. elegans*.** No trend
  should be fitted to this. The real/null ratio is monotone in density across
  the original four and is not across six, and it is not monotone in size
  under either count; with six points, two of them a second reconstruction of
  a species already present, that is an observation and not a finding. §3.8
  tests the density reading directly by thinning four connectomes onto a
  common density and finds it fails there — which removes density as an
  explanation of the ordering without supplying another. The
  nine graphs of §3.4 do not help: they are one brain region of one species,
  eight of them one developmental series, so they add replicates and controls
  rather than systems. Mammalian cortex [13] is the point that would matter.
- **Thinning is not development, and this paper does not claim it is.**
  §3.4's control removes an adult's weakest connections; a newborn is missing
  connections it has not yet grown. The control therefore shows that a graph
  of that density from that reconstruction sits above its null, which is
  enough to withdraw the developmental reading, and is not enough to
  establish that density *causes* the age trend. What would settle it is a
  second developmental series from a different laboratory, which does not
  exist.
- **This is wiring, not dynamics.** Nothing here measures what any circuit
  computes.

## 5. What this does and does not say about consciousness

It supplies the theories of §1 with a quantity whose importance they assert
but which has been measured only once before, on a 297-node network with a
weaker null and without certificates [16]: how much of a nervous system's
connectivity is irreducible to any hierarchy, at whole-organism scale.

The direction of the result is worth stating carefully, because it is not the
one we expected. The six whole nervous systems here are, with one exception,
not unusually recurrent for their wiring statistics — they are unusually
*resolvable*, carrying more reciprocity than chance while still admitting a
more feedforward arrangement than chance allows. If recurrence is the
substrate those theories require, then whatever makes it special is not its
quantity, since by that measure these brains have less of it than random
graphs with the same degrees.

That sentence has to be read with §3.4 beside it. Whether a given connectome
lands above or below its own degree sequence turns out to depend on how
deeply it was reconstructed and where the synapse threshold was put, by more
than it depends on which animal it came from. A theory that wanted to rest on
the sign of this comparison would be resting on the reconstruction. What the
certificates give such a theory is the quantity itself — an exact 3.81% in
one nervous system, bracketed elsewhere — and an honest account of how far it
moves.

We make no claim that any of these animals is conscious. A fly is not
conscious in any settled sense and a worm certainly is not. This is a
property of wiring, and a measurement is a precondition for addressing such
questions rather than an answer to one.

## 6. Methods

**Graphs.** FlyWire from the challenge distribution [1,15]; hemibrain v1.2
traced non-cropped neurons [3]; larva from the published multigraph [4],
summing the four compartment-pair edge types; *C. elegans* from the typed
White et al. reconstruction [5,6] as distributed by the OpenWorm Connectome
Toolbox, a composite over animals, **chemical synapses only**. Gap junctions
are electrically symmetric and appear as reciprocal pairs no ordering can
resolve, manufacturing recurrence from connections that have no direction to
be wrong about; a catalogue copy of this connectome that merges them, and
whose documentation states its edge directions are undocumented, was
discarded after 29% of its reciprocal pairs were found to carry exactly equal
weights. Self-loops dropped, connections below two synapses discarded.

The developmental series of §3.4 is the NemaNode export published with
Witvliet et al. [18] — eight reconstructions of the *C. elegans* brain and,
in the same distribution and the same volume, White's adult head. These are
head reconstructions, not whole animals, so their percentages are comparable
with each other and not with the whole-animal rows of §3.1. They name each
body-wall muscle individually; muscle takes 8–19% of weight and sends none,
which depresses the raw percentages but not the real/null ratio, because
rewiring preserves out-degree and so leaves muscle a pure sink in the nulls
too. NemaNode's White adult carries muscle connectivity added by the Zhen lab
in 2020 and is used here as a second reconstruction of that head, which is
what it is.

**Nulls.** `mfas_code/rewire.py`, double-edge swaps at ten attempts per
connection, rejecting self-loops and duplicates, weights travelling with
their source. Each generated file is re-read and asserted to have identical
in- and out-degree per node, identical out-strength per node, and an
identical weight multiset. Reciprocal pairs are not forbidden. Seeds are
recorded and the nulls are reproducible.

**Orderings and bounds.** SpringRank initialisation [9] then iterated local
search [14]; greedy cycle packing over 2-cycles, 3-cycles and longer cycles
by bounded search. Real and null graphs were run through identical pipelines
and budgets so the ceilings are comparable.

**Verification.** Every ordering re-scored by an independent implementation
that re-reads graph and ordering from disk and shares no code with the
solver; every packing re-verified cycle by cycle. The *C. elegans* and larval
packings are in `certificates/` and the nine developmental ones in
`development/certificates/` beside the orderings they bracket; the FlyWire
packing runs to 1.6 million cycles and is regenerated rather than stored.

**A correction to [14].** The FlyWire floor reported there as 9.76% came from
a packing whose 3-cycle sweep hit its time limit after 108,374 of 136,648
nodes. Complete runs do substantially better. The best packing we hold forces
5,457,412 units, verified at 1,596,274 cycles with no over-used connection:
the floor is 13.02% and the bracket is [13.02%, 15.18%]. An earlier complete
run reached 5,291,688 (12.63%); where that figure still appears in this
repository's run-history tables, it is a record of that particular run.

**Robustness of the floor.** Because any subset of a valid packing is itself a
valid packing, the floor can be recomputed exactly for a damaged graph by
dropping the cycles that use a deleted connection. Deleting 10% of
connections at random costs 2.17 points of the FlyWire floor and 2.74 of
hemibrain's; deleting every connection below 11 synapses — 84% of FlyWire's
connections — still leaves 6.25% forced backward in FlyWire and 11.87% in
hemibrain. The worm's floor, resting on 97 cycles rather than hundreds of
thousands, reaches zero under the same treatment. What survives tracks
connections per cell rather than cell count, which is the same density
ordering §3 finds behind the values themselves; the ordering of the systems
in the table above is preserved under every error model tested. See
`ROBUSTNESS.md`.

## 7. AI use declaration

Generative AI was used as a research tool in this work, not only as writing
assistance. Claude (Anthropic) wrote the solver, the bound, the null-model
code and the analysis, ran the experiments, proposed the framing of
irreducible recurrence as a measurable quantity, and drafted this manuscript.
It also ran the adversarial audit and the null-model test that overturned
this paper's original thesis. The author set the direction, decided which
lines to pursue, ran the verification scripts, read the code and the cited
sources, checked the figures and quoted numbers against the data, and takes
full responsibility for this paper, including its claims and references. No
AI system is an author, and none could be: accountability for a scientific
claim cannot be delegated to a model.

---

## References

1. Dorkenwald S, et al. Neuronal wiring diagram of an adult brain. *Nature* **634**, 124–138 (2024).
2. Schlegel P, et al. Whole-brain annotation and multi-connectome cell typing of *Drosophila*. *Nature* **634**, 139–152 (2024).
3. Scheffer LK, et al. A connectome and analysis of the adult *Drosophila* central brain. *eLife* **9**, e57443 (2020).
4. Winding M, et al. The connectome of an insect brain. *Science* **379**, eadd9330 (2023).
5. White JG, Southgate E, Thomson JN, Brenner S. The structure of the nervous system of the nematode *Caenorhabditis elegans*. *Philosophical Transactions of the Royal Society B* **314**(1165), 1–340 (1986).
6. Varshney LR, Chen BL, Paniagua E, Hall DH, Chklovskii DB. Structural properties of the *Caenorhabditis elegans* neuronal network. *PLoS Computational Biology* **7**(2), e1001066 (2011).
7. Karp RM. Reducibility among combinatorial problems. In Miller RE, Thatcher JW (eds), *Complexity of Computer Computations*, 85–103. Plenum Press (1972).
8. Eades P, Lin X, Smyth WF. A fast and effective heuristic for the feedback arc set problem. *Information Processing Letters* **47**(6), 319–323 (1993).
9. De Bacco C, Larremore DB, Moore C. A physical model for efficient ranking in networks. *Science Advances* **4**, eaar8260 (2018).
10. Lamme VAF. Towards a true neural stance on consciousness. *Trends in Cognitive Sciences* **10**(11), 494–501 (2006).
11. Mashour GA, Roelfsema P, Changeux J-P, Dehaene S. Conscious processing and the global neuronal workspace hypothesis. *Neuron* **105**(5), 776–798 (2020).
12. Tononi G, Boly M, Massimini M, Koch C. Integrated information theory: from consciousness to its physical substrate. *Nature Reviews Neuroscience* **17**(7), 450–461 (2016).
13. MICrONS Consortium. Functional connectomics spanning multiple areas of mouse visual cortex. *Nature* **640**(8058), 435–447 (2025).
14. Mandody A. A maximally feedforward ordering of the *Drosophila* connectome recovers its processing hierarchy and replicates across two brains (companion manuscript, 2026).
15. FlyWire Connectome MFAS Challenge. https://codex.flywire.ai/app/mfas_challenge?dataset=fafb
16. Zhao J-H, Zhou H-J. Feedback arcs and node hierarchy in directed networks. *Chinese Physics B* **26**(7), 078901 (2017). arXiv:1612.05347.
17. Cook SJ, et al. Whole-animal connectomes of both *Caenorhabditis elegans* sexes. *Nature* **571**, 63–71 (2019).
18. Witvliet D, et al. Connectomes across development reveal principles of brain maturation. *Nature* **596**, 257–261 (2021).

---

## Notes for the author, not for the draft

- **This paper's thesis was replaced, not patched.** The original claimed
  irreducible recurrence rises with nervous-system size. A degree-preserving
  null showed the whole pattern follows from density, so that claim is
  withdrawn in §3.2 rather than hedged. The surviving result is the opposite
  sign and better controlled. Do not let it drift back; the size framing is
  not supported.
- **The male's uniqueness lasted one afternoon.** The 30 November draft put
  "the *C. elegans* male is not" in the title. The Witvliet series measured
  the same day found five more systems proved above their nulls, one of them
  further above than the male. The title and abstract were rewritten rather
  than qualified. The male's own numbers never moved, and the
  male/hermaphrodite pair is still the only ratio comparison here that holds
  reconstruction *and* density fixed — that is what to defend, not primacy.
- **§3.4's control cuts against this paper's own interest, which is why it
  is in it.** Thinning an adult to a newborn's density puts it *further*
  above its null than the newborn. That killed a clean developmental story
  and forced the withdrawal of the §4 claim that the ratio is robust to the
  synapse threshold. Do not let either drift back. If a referee likes the
  developmental trend, the answer is that it is confounded with density at
  Spearman +0.994 and the control went the wrong way.
- **What would actually settle the developmental question** is a second
  developmental series from another laboratory, or the same series
  reconstructed to a matched depth at every age. Neither exists. Do not
  substitute more solver budget for either.
- **Priority: checked, and it bit.** Zhao & Zhou 2017 [16] ran near-minimal
  feedback arc sets on real directed networks including the 297-node worm,
  compared them against direction-randomised ensembles, and reported exactly
  the feedback-scarcity direction this paper found. The novelty claim is
  narrowed accordingly in the abstract, §1, §3.3 and §5: what is ours is the
  certificate, the weighting, the degree-preserving null and the scale — not
  the direction of the effect. Their worm network is also the merged
  gap-junction dataset this paper rejects in Methods, which is worth a
  sentence if a referee raises it.
- **§3.8 is the only control so far that came back in this paper's favour,
  and it was nearly not run.** The larva looked immune to thresholding across
  ≥2 to ≥10 and was written up that way for an afternoon. It turns at ≥12;
  the first reading was wrong because the sweep stopped one step short of the
  worms' density range. Two things came out of going further. The mechanism
  earlier drafts of §3.4 and §3.5 gave — a real graph's six-to-eight-fold
  excess of reciprocated weight over its null — predicts nothing, and is
  replaced by the share of the certified floor that reciprocity supplies,
  which differs between connectomes by nearly a factor of two. And matching
  density does not make two connectomes agree, which removes density as the
  explanation of §3.3's ordering. Do not let the second be reported as
  evidence that the ordering is *biological*: reconstruction is confounded
  with species in every pair, and the same animal rescored moves half as far
  as the cross-phylum gap.
- **Carried from the audit, now checked.** `AUDIT.md` closes all three: the
  glutamate region confound (30.9% backward in the optic lobe against 15.8%
  in the central brain, which makes the FlyWire/hemibrain disagreement an
  optic-lobe effect rather than a failed replication), the top-feedback
  ranking, and the priority question. The first two affect [14], not this
  paper; the third is the Zhao & Zhou bullet above.
