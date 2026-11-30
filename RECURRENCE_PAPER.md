# Most nervous systems are wired less recurrently than their own degree sequences require — the *C. elegans* male is not

**Adithya Mandody**, independent researcher.
Draft, 27 November 2026. Code and data: https://github.com/adithyamandody/flywire-mfas

---

## Abstract

Order the neurons of a connectome however you like and some synaptic weight
still points backward. The minimum over all orderings is a property of the
wiring, not of any algorithm — the share of connectivity that no feedforward
hierarchy can account for. We measure it with certificates on both sides, a
cycle packing below and an exhibited ordering above, in six nervous systems
spanning two phyla. In the *Caenorhabditis elegans* hermaphrodite the two
bounds meet exactly, at 3.81%. We first asked whether this quantity grows with nervous-system
size, and report that **it does not**: degree-matched random graphs reproduce
the entire pattern, including its non-monotone step, from network density
alone. What survives that control is a different result, pointing the
opposite way. Compared against random graphs carrying its own degree sequence
under the same solver effort, **five of the six nervous systems we measured
are less irreducibly recurrent than chance**, by ratios of 0.64 to 0.90.
**The exception is the *C. elegans* male, at 1.25**, and it is the second
comparison here settled by certificates rather than estimated: its proved
floor exceeds the backward weight of an exhibited ordering of every one of
its nulls. The hermaphrodite of the same species, scored by the same
laboratory in the same study, is at 0.87, so density cannot account for the
difference — the two sexes' nulls are near-identical.
Zhao and Zhou reported this direction for the 297-node *C. elegans* network
in 2016 [16], against a weaker null; we confirm it with a degree-preserving
null, by weight rather than arc count, with certificates, and on connectomes
orders of magnitude larger.
This holds although the real connectomes carry three to fifty-five times more
weight on reciprocated connections than their nulls do — the property that
most directly forces backward weight. Most real nervous systems are therefore
arranged so that their recurrence is unusually resolvable into a hierarchy,
not unusually abundant; at least one is not. We also report how far this
quantity moves under reconstruction: the same hermaphrodite scored by two
laboratories thirty-three years apart gives 0.64 and 0.87, a shift comparable
to the differences between systems, which bounds what any single number here
can be taken to mean.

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

This paper reports that measurement in six nervous systems, and the result
of subjecting it to the obvious control. It is a companion to work on a single
connectome [14], which established the ordering method on the adult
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
offer it as a law.

### 3.3 Against its own degree sequence, most brains are less recurrent — one is not

The same table, read down its last two columns, gives the result that does
survive (Figure 1):

| system | real / null | |
|---|---|---|
| *C. elegans* herm. (White 1986) | **0.64** | proved below |
| *C. elegans* herm. (Cook 2019) | 0.87 | |
| larva | **0.67** | |
| FlyWire | **0.79** | |
| hemibrain | **0.90** | |
| ***C. elegans* male (Cook 2019)** | **1.25** | **proved above** |

Five of the six are less irreducibly recurrent than random graphs built from
their own degrees, by 10% to 36%. **The sixth is not, and it is the one case
where the excess is certified rather than estimated.**

The male matters more than a sixth data point because of what it is not. It
is not a density effect: the two sexes' null ceilings are 9.86% and 9.89%,
indistinguishable, while their real values are 12.33% and 8.65%. It is not
a coarse-graining artefact, the one way we already knew this ratio can be
driven above 1 — aggregating the larva to 93 clusters flips it from 0.67 to
1.21 — because the male graph is at cell level like every other row. And it
is not confined to male-specific circuitry: restricted to the 210 cells the
two sexes share, the male is still above its null at 1.22 and the
hermaphrodite still at its own, 1.01.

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

### 3.4 And it holds against the reciprocity they carry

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

The male is the informative case again. It carries the most reciprocated
weight of any *C. elegans* graph here, 31.5%, and it is the one system that
does **not** finish below its null. Read together, the five below-null
systems look like brains that carry heavy reciprocity and arrange it so a
hierarchy can still absorb it; the male looks like one that does not. We
report the pattern and do not claim to explain it.

### 3.5 How much of this is proved

Two comparisons are settled by certificates, and they point opposite ways.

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

For the remaining four the comparison is between ceilings at equal solver
effort — the same initialiser, search and time budget on real and null alike.
That is an estimate, not a proof. It would be wrong only if the solver were
systematically several points worse on random graphs than on real ones;
replicate spread is 0.16 points or less outside the worm, and the runs were
near-flat at their budgets. The floor shortcut is unavailable here because
rewiring destroys reciprocity (§3.4), and cycle packing is a weak certificate
on a graph with few 2-cycles.

### 3.6 The orderings recover each animal's axis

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

## 4. Limitations

- **Dataset effects are nearly half the between-system differences.**
  Restricting our FlyWire ordering to FlyWire's own central brain gives a
  16.27% ceiling for the tissue where hemibrain certifies an 18.96% floor.
  Two reconstructions of the same tissue in the same species disagree by at
  least 2.7 points. Any cross-system difference smaller than about 3 points
  should be treated as indistinguishable from reconstruction method.
- **The same animal, rescored, moves this measure further than most
  between-system differences do.** Restricted to the 273 cells both
  reconstructions contain, the *C. elegans* hermaphrodite reads 4.79% in
  White et al. [5] and 9.83% in Cook et al. [17]: Cook scored about 50% more
  connections among the same cells, and irreducible recurrence followed. The
  real/null ratio moves correspondingly, 0.78 to 0.93. That shift is of the
  same order as the sex difference we report (1.01 to 1.22 on shared cells),
  which is the sharpest limit on reading any single ratio here. The sex
  comparison survives it only because both sexes come from one laboratory,
  one method and one study; the male has been reconstructed once, ever, so
  what §3.5 proves is a statement about this male connectome against its own
  nulls, not about males.
- **Restricted graphs are comparable only with each other.** Cutting a
  connectome down to a shared cell set changes its denominator and its
  density, so the 4.79%, 9.83%, 10.52% and 8.16% figures above belong with
  their own counterparts and never beside a whole-animal number.
- **The threshold is not a neutral choice.** Re-scoring at higher synapse
  thresholds, the larva runs 13.11% → 5.89% between ≥2 and ≥10 while
  hemibrain runs 20.87% → 17.07%. The datasets do not respond alike, so
  fixing a nominal synapse count fixes a number rather than a meaning. The
  real/null comparison is more robust to this than the raw values, because
  the null is rebuilt from whatever graph the threshold produces.
- **The denominators differ structurally.** Weight outside any strongly
  connected component can never be backward. That is 50.8% of the worm, 5.0%
  of the larva and 1.0% of hemibrain, so the raw percentages are fractions of
  very different things.
- **"297 cells" is not 297 neurons.** The *C. elegans* source lumps the
  entire musculature into one node, which receives 20.3% of all weight as a
  pure sink. Removing it, the same certified floor of 262 reads 4.78% rather
  than 3.81%. The 3.81% is exact for the graph as defined; the graph includes
  a modelling convenience.
- **Six systems, three *Drosophila* and three *C. elegans*.** No trend should
  be fitted to this. The real/null ratio is monotone in density across the
  original four and is not across six, and it is not monotone in size under
  either count; with six points, two of them a second reconstruction of a
  species already present, that is an observation and not a finding.
  Mammalian cortex [13] is the point that would matter.
- **This is wiring, not dynamics.** Nothing here measures what any circuit
  computes.

## 5. What this does and does not say about consciousness

It supplies the theories of §1 with a quantity whose importance they assert
but which has been measured only once before, on a 297-node network with a
weaker null and without certificates [16]: how much of a nervous system's
connectivity is irreducible to any hierarchy, at whole-organism scale.

The direction of the result is worth stating carefully, because it is not the
one we expected. These nervous systems are not unusually recurrent for their
wiring statistics — they are unusually *resolvable*, carrying more
reciprocity than chance while still admitting a more feedforward arrangement
than chance allows. If recurrence is the substrate those theories require,
then whatever makes it special is not its quantity, since by that measure
brains have less of it than random graphs with the same degrees.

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
packings are in `certificates/`; the FlyWire packing runs to 1.6 million
cycles and is regenerated rather than stored.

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

---

## Notes for the author, not for the draft

- **This paper's thesis was replaced, not patched.** The original claimed
  irreducible recurrence rises with nervous-system size. A degree-preserving
  null showed the whole pattern follows from density, so that claim is
  withdrawn in §3.2 rather than hedged. The surviving result is the opposite
  sign and better controlled. Do not let it drift back; the size framing is
  not supported.
- **Only the worm comparison is proved.** §3.5 says so. If a referee presses
  on the other three, the answer is more solver budget on the nulls, not a
  stronger claim.
- **Priority: checked, and it bit.** Zhao & Zhou 2017 [16] ran near-minimal
  feedback arc sets on real directed networks including the 297-node worm,
  compared them against direction-randomised ensembles, and reported exactly
  the feedback-scarcity direction this paper found. The novelty claim is
  narrowed accordingly in the abstract, §1, §3.3 and §5: what is ours is the
  certificate, the weighting, the degree-preserving null and the scale — not
  the direction of the effect. Their worm network is also the merged
  gap-junction dataset this paper rejects in Methods, which is worth a
  sentence if a referee raises it.
- **Carried from the audit, still to verify:** the glutamate region confound,
  and the claim that the companion paper's top-feedback ranking is really a
  size ranking. Both affect [14], not this paper.
