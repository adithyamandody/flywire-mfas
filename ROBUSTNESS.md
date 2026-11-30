# Does the floor survive a wrong connectome?

*30 November 2026*

Every number in `RECURRENCE_PAPER.md` assumes the connectome is correct. It
is not. Reconstructions of the same circuit disagree with each other enough
to change the models trained on them [Oct 2026, arXiv:2610.29205]; a
single-synapse connection in hemibrain has roughly a 2-in-5 chance of
reappearing in one FlyWire hemisphere and 1-in-6 of appearing in both;
FlyWire itself requires five synapses before calling a connection at all.

This measures what the certified floor does when the graph is damaged.

## Why this is provable rather than estimated

A cycle packing proves a floor: every directed cycle must contain at least
one backward connection in any ordering, so the summed cycle weight is
forced backward no matter how the neurons are arranged.

**Any subset of a valid packing is still a valid packing.** Delete some
connections, drop every cycle that used one, and what remains is a genuine
certificate for the damaged graph — the cycles are still real cycles, and no
connection is used beyond its weight because usage only went down.

So the robustness result is itself a proof. No re-solving, no re-packing, no
simulation needed. `mfas_code/robust.py` does it from the certificate alone.

Deletion is also the conservative direction. A connection that exists but is
*missing* from the data can only add cycles, so it can only raise the floor.
Spurious connections are what hurt, and deleting is how we test for them.

## Three error models

- **uniform** — each connection is independently wrong with probability p.
  Closed form: a cycle of length k survives with probability (1−p)^k.
  Simulated as well; the two agree to within 0.06 points.
- **weak-first** — every connection below k synapses is deleted. The
  realistic model, since weak connections are the ones the field already
  distrusts.
- **adversarial** — connections deleted in order of how much packed weight
  each carries. Pessimistic in two ways: it assumes errors land exactly where
  they hurt most, which no real reconstruction does.

## Result

Floors as a percentage of the damaged graph's own total weight:

| system | connections | floor | unif 1% | unif 10% | <3 syn | <5 syn | <11 syn |
|---|---:|---:|---:|---:|---:|---:|---:|
| *C. elegans* (≥2 syn) | 1,318 | **3.811%** | 3.761% | 3.345% | 2.434% | 1.687% | **0.000%** |
| *C. elegans* (≥1 syn) | 2,386 | **6.295%** | 6.206% | 5.456% | 2.350% | 1.644% | **0.000%** |
| *D.* larva | 58,489 | **11.791%** | 11.574% | 9.771% | 8.035% | 5.020% | 2.399% |
| FlyWire, whole brain | 5,657,719 | **13.021%** | 12.789% | 11.896% | 10.744% | 9.466% | **6.254%** |

Adversarial deletion, worst case reached:

| system | connections deleted | floor |
|---|---:|---:|
| *C. elegans* (≥2 syn) | 100 (7.6%) | 1.010% |
| *D.* larva | 10,000 (17.1%) | 2.577% |
| FlyWire | 100,000 (1.8%) | 9.159% |

## What it says

**1. Random error is harmless.** Ten per cent of connections deleted at
random costs between 0.47 and 2.17 points everywhere — 12% to 17% of the
floor. No conclusion in either paper turns on that.

**2. Systematic weak-connection error is the real exposure**, and it is far
worse than random error of the same magnitude. Deleting FlyWire's
2-synapse connections removes 29% of its connections but costs 2.28 points,
about what 10% random deletion costs. The floor leans on weak connections
disproportionately, because a cycle's contribution is capped by its weakest
link and dies entirely if that link goes.

**3. Robustness scales with size, sharply.** FlyWire's floor never reaches
zero under any model tested: delete every connection below 11 synapses — 84%
of all connections, carrying 47% of all weight — and 6.25% is still forced
backward. *C. elegans* collapses to exactly zero under the same treatment.
The mechanism is redundancy: FlyWire's packing holds 1,596,274 cycles,
*C. elegans*'s holds 97, and every one of those 97 is load-bearing.

**4. The cross-species comparison survives.** This is the claim that
mattered, and the ordering holds under every model:

| | worm | larva | FlyWire |
|---|---:|---:|---:|
| as published | 3.81% | 11.79% | 13.02% |
| 10% uniform error | 3.35% | 9.77% | 10.85% |
| all <5 syn deleted | 1.69% | 5.02% | 9.47% |

Monotone throughout, and the gap *widens* under weak-connection deletion
rather than closing. The trend is not an artefact of reconstruction error.

**5. But the error models are not comparable across datasets.** Each
connectome was built by a different group with different thresholds — the
FlyWire graph here has no connection below 2 synapses, the larva none below
2, the *C. elegans* min-1 graph is 45% single-synapse. So "delete everything
below 5 synapses" means something different in each. The ordering surviving
is meaningful; the exact perturbed values are not comparable between rows.

## Two defects found in our own material

**The published floor understates what we can prove.** Both papers report
the FlyWire floor as 12.63% (5,291,688 units, 1,513,396 cycles). The packing
on disk is a later, better one: **1,596,274 cycles forcing 5,457,412 units,
a floor of 13.021%**, re-verified here with zero invalid cycles and zero
over-used connections. The bracket tightens from [12.63%, 15.18%] to
**[13.02%, 15.18%]**, from 2.55 points to 2.15. They were conservative
rather than wrong. *Both papers and the supporting documents now carry
13.02%; the run-history tables in `README.md` and `NULLMODEL.md` keep the
older figure, because there it is a record of what a particular run did.*

**The stored certificate is truncated.** `runs/fw_cycles_full.txt` ends
mid-number — the writing process was cut off — so `check_bound.py` rejects
the file as a whole. The 1,596,274 complete lines before it are all valid.
`runs/` is gitignored, which is why this was never caught. A certificate
that fails its own verifier is worse than no certificate. *Fixed: the file
has been truncated to its last complete line and now verifies clean.*

## Not covered

The hemibrain. Its packing was never stored — `certificates/README.md` says
the two large packings are not kept, and only the logs survive in `runs/hb/`.
Re-running it is the one piece needed to complete the table.

## Reproducing

```
python3 -I mfas_code/robust.py mfas_data/worm_graph_w2.csv certificates/celegans_min2_cycles.txt
python3 -I mfas_code/robust.py mfas_data/larva_graph.csv certificates/larva_cycles.txt
python3 -I mfas_code/robust.py mfas_data/graph.csv runs/fw_cycles_full.txt --trials 2
```
