# Macaque cortex: a negative result, and a warning about scale

## What was attempted

Macaque interareal cortical connectivity (Markov et al. 2014) was the closest
usable approach to a human answer. It is primate, and — unlike human diffusion
MRI — its connections are **directed**, because they come from retrograde
tracer injections rather than from fibre orientation. If irreducible recurrence
was going to be measured in a primate, this was the only data that could do it.

The graph is the **29 x 29 edge-complete subgraph**: the 29 areas Markov's
group injected, so every one of the 812 possible directed pairs was actually
looked for. Areas that were never injected are excluded, because for those
"no connection reported" and "never measured" are indistinguishable.

| | |
|---|---|
| areas | 29 |
| connections | 536 (density 66%) |
| total weight | 147,360,139 (FLN x 10^7) |

Direction was verified rather than assumed. In a retrograde injection the
**injected** area is the target and the labelled areas are the sources. The
injected column holds 29 distinct areas and its FLN values sum to 1.000 per
injection, which only the target column can do. 0 of 39 injections failed that
check.

## Result 1: the bracket is tight

| | weight | share |
|---|---:|---:|
| forward, best ordering found | 103,083,903 | 69.954% |
| forward, certified upper bound | 103,238,014 | 70.058% |

**Irreducible recurrence lies in [29.942%, 30.046%]** — an interval 0.104
points wide, the tightest of any system measured here. Both ends are checked by
`score.py` and `check_bound.py`, which re-read graph and ordering from disk and
share no code with the solver.

Taken alone this looks like a headline: macaque cortex at ~30% would be far
above the fly central brain (18.96–20.87%), the larva (11.79–13.11%) and
*C. elegans* (3.81%). It is not a headline. The next two results say why.

## Result 2: the ordering does not recover the cortical hierarchy

Macaque is the one system here with a published ground-truth hierarchy to check
against. Correlating the computed ordering with the hierarchy values shipped in
the same dataset (`hierarchy_Markov.csv`), over the 10 areas the two share:

**Spearman = −0.19.** No relationship. V1 lands at position 28 of 29.

This is not a solver failure — the bound proves the ordering is within 0.104
points of optimal. It is a statement about the data: **the macaque hierarchy is
not in the connection weights.** Markov's hierarchy is derived from SLN, the
fraction of labelled neurons in supragranular layers — *where in the cortical
sheet* an axon originates. FLN, the weight used here, is *how many* neurons
project. The two are different measurements, and only the laminar one carries
the hierarchy. Reciprocal pairs bear this out: V1→V2 and V2→V1 differ by 4%.

For contrast, in FlyWire the ordering *does* recover the sensory-to-motor axis
from wiring alone. That worked at neuron level. It does not transfer.

## Result 3: the 30% is mostly aggregation, not primate biology

Degree-matched nulls (20 double-edge-swap rewirings, which preserve in- and
out-degree, the weight multiset and out-strength) give **85.12% forward on
average, so 14.88% backward**. The real network is therefore **2.02x more
recurrent than its own degree sequence requires**.

That was the opposite sign from every other system measured at the time:

| system | real/null recurrence |
|---|---:|
| *C. elegans* | 0.64 |
| *Drosophila* larva | 0.67 |
| fly whole brain (FlyWire) | 0.79 |
| fly central brain (hemibrain) | 0.90 |
| **macaque cortex (areas)** | **2.02** |

**It is no longer alone.** Measurements on 30 November 2026 put the
*C. elegans* male at 1.25 (`WORM_SEXES.md`) and five developing *C. elegans*
brains between 1.16 and 1.68 (`DEVELOPMENT.md`), all cell-level graphs and
all proved. Macaque remains the highest and the only one that is not at cell
level, which is exactly the objection this document goes on to make about it.

A sign flip exactly at the primate is the kind of result that should be
distrusted before it is believed. The obvious confound is that macaque is the
only entry measured at **region** level; the rest are neurons. So the confound
was tested directly, by coarse-graining a neuron-level connectome and
re-measuring it.

The larva was grouped into the 93 clusters its own annotation file defines
(`mfas_code/coarsen.py`), within-cluster weight dropped, and the result solved
and null-tested identically:

| larva | recurrence | null | real/null |
|---|---:|---:|---:|
| neuron level (2,923 neurons) | 11.79–13.11% | — | 0.67 |
| cluster level (93 clusters) | **23.75%** | 19.64% | **1.21** |

Coarse-graining the *same animal* roughly doubles its measured recurrence and
flips its real/null ratio from 0.67 to 1.21 — from "less recurrent than its
degree sequence requires" to "more". No biology changed; only the resolution.

The mechanism is visible in the reciprocity statistics. Aggregation manufactures
reciprocal pairs: two regions holding any neurons wired in opposite directions
become a bidirectional pair, and weight inside such a pair cannot all be ordered
forward.

| | reciprocated connections | weight in reciprocated pairs |
|---|---:|---:|
| larva, neurons | 19.0% | 20.5% |
| larva, 93 clusters | 70.9% | 89.3% |
| macaque, 29 areas | 79.9% | 98.8% |

Macaque sits at the extreme of the same progression, reached by the same route.

## Conclusion

1. **The macaque measurement is correct and tightly certified, and it does not
   mean what it appears to mean.** [29.94%, 30.05%] is a true statement about
   the 29-area FLN graph. It is not evidence that primate cortex is more
   recurrent than an insect brain.
2. **Recurrence measured this way is not scale-free.** Area-level and
   neuron-level connectomes cannot be placed on one axis. The comparison in
   `RECURRENCE_PAPER.md` is safe only because every system in it is
   neuron-level; macaque must not be added to that table.

   This cuts both ways, and it is worth keeping in view: coarse-graining the
   larva flipped its real/null ratio from 0.67 to 1.21, so aggregation is a
   known way to push this ratio above 1. When the *C. elegans* male later
   turned up at 1.25 (`WORM_SEXES.md`), this was the first explanation to
   rule out — and it does not apply, because the male graph is at cell level
   like every other row in that table.
3. **A primate number needs primate neurons.** No directed neuron-level primate
   connectome exists. H01 human cortex was fragments (`H01_NOTE.md`); human MRI
   is undirected. Until such data exists the honest answer for primates is that
   the question cannot yet be asked, not that it has been answered at 30%.

The useful output of this branch is therefore the warning, not the number:
**aggregating a connectome into regions inflates its apparent recurrence and can
reverse its comparison against a null.** Anyone comparing a region-level
connectome against a neuron-level one is measuring resolution, not biology.

## Reproducing

```
python3 -I mfas_code/build_macaque.py Markov2014_FLN_rawdata.csv \
        mfas_data/macaque_graph.csv mfas_data/macaque_ann.tsv
./mfas_code/springrank mfas_data/macaque_graph.csv runs/macaque/init.csv
./mfas_code/ilsg mfas_data/macaque_graph.csv runs/macaque/out.csv 60 1 runs/macaque/init.csv
python3 -I mfas_code/score.py mfas_data/macaque_graph.csv runs/macaque/out.csv

python3 -I mfas_code/coarsen.py mfas_data/larva_graph.csv \
        mfas_data/larva_ann.tsv cluster larva_coarse.csv
```

Source data: `Markov2014_FLN_rawdata.csv` and `hierarchy_Markov.csv` from the
INM-6 `multi-area-model` repository, which redistributes the tables of
Markov, N. T. et al. (2014), *A weighted and directed interareal connectivity
matrix for macaque cerebral cortex*, Cerebral Cortex 24(1), 17–36, and
Markov, N. T. et al. (2014), *Anatomy of hierarchy: feedforward and feedback
pathways in macaque visual cortex*, J. Comp. Neurol. 522(1), 225–259.
