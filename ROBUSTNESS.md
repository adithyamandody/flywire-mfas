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
| FlyWire, whole brain | 5,657,719 | **13.021%** | 12.789% | 10.847% | 10.744% | 9.466% | **6.254%** |
| hemibrain, central brain | 1,764,123 | **18.958%** | 18.670% | 16.214% | 15.793% | 13.635% | **11.869%** |

Adversarial deletion, worst case reached:

| system | connections deleted | floor |
|---|---:|---:|
| *C. elegans* (≥2 syn) | 100 (7.6%) | 1.010% |
| *D.* larva | 10,000 (17.1%) | 2.577% |
| FlyWire | 100,000 (1.8%) | 9.159% |
| hemibrain | 100,000 (5.7%) | 10.465% |

## What it says

**1. Random error is harmless.** Ten per cent of connections deleted at
random costs between 0.47 and 2.74 points everywhere — 12% to 17% of the
floor in every system. No conclusion in either paper turns on that.

**2. Systematic weak-connection error is the real exposure**, and it is far
worse than random error of the same magnitude. Deleting FlyWire's
2-synapse connections removes 29% of its connections but costs 2.28 points,
about what 10% random deletion costs. The floor leans on weak connections
disproportionately, because a cycle's contribution is capped by its weakest
link and dies entirely if that link goes.

**3. Robustness scales with connection density, not size.** Delete every
connection below 11 synapses and *C. elegans* collapses to exactly zero, the
larva keeps 2.40%, FlyWire 6.25% and hemibrain 11.87%. That ordering is
monotone in connections per cell — 4.4, 20.0, 41.4, 81.2 — and not in cell
count: hemibrain has a sixth of FlyWire's neurons and is the most robust of
the four under every model tested.

The mechanism is redundancy in the certificate. Cycles per cell run 0.3,
5.0, 11.7, 30.8 in the same order, so a denser graph spreads its floor over
more cycles and loses less when any one connection goes. *C. elegans*'s
packing is 97 cycles and every one of them is load-bearing.

This is the same density ordering `NULLMODEL.md` found behind the recurrence
values themselves. Hemibrain being both the densest and the most robust, at
a sixth of FlyWire's size, is the case that separates the two explanations.

**4. The comparison between systems survives.** This is the claim that
mattered, and the ordering holds under every model:

| | worm | larva | FlyWire | hemibrain |
|---|---:|---:|---:|---:|
| as published | 3.81% | 11.79% | 13.02% | 18.96% |
| 10% uniform error | 3.35% | 9.77% | 10.85% | 16.21% |
| all <5 syn deleted | 1.69% | 5.02% | 9.47% | 13.64% |

Monotone throughout, and the gap *widens* under weak-connection deletion
rather than closing. The trend is not an artefact of reconstruction error.
Hemibrain is the adult fly central brain rather than a fourth species, so it
belongs beside FlyWire rather than at the end of a species series — but it
sits above FlyWire in every row, as the whole-brain/central-brain difference
predicts.

**5. But the error models are not comparable across datasets.** Each
connectome was built by a different group with different thresholds — the
FlyWire graph here has no connection below 2 synapses, the larva none below
2, the *C. elegans* min-1 graph is 45% single-synapse. So "delete everything
below 5 synapses" means something different in each. The ordering surviving
is meaningful; the exact perturbed values are not comparable between rows.

## Defects found in our own material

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

**A stale comparison in three files.** `PAPER.md`, `HEMIBRAIN.md` and
`README.md` each said hemibrain's ordering was within 1.91 points of its
ceiling "against 5.42 for FlyWire". The 5.42 was the gap to the superseded
90.24% bound, i.e. the 9.76% floor. Against the current 86.979% ceiling
FlyWire's gap is 2.15, so the contrast was never as sharp as written. *Fixed
in all three; the argument it supports — that neither low forward share is a
weak search — survives, because both orderings are close to their ceilings.*

**A wrong cell in this document.** The FlyWire row's "unif 10%" column held
11.896%, which is the p=0.05 figure; the correct p=0.10 value is 10.847%.
Every other cell in the table was re-run and checked against its raw output.
The prose and the cross-system table always had the right number.

## Not covered

Every system in `RECURRENCE_PAPER.md` is now here. Two things still are not.

**A mammalian point.** `H01_NOTE.md` records why human cortex cannot yet
supply one, and why MICrONS mouse would inherit the same caveat.

**False merges.** Everything above is deletion, which is the conservative
direction. A reconstruction that *invents* connections adds cycles, and a
packing cannot bound what a spurious cycle does to an ordering. Nothing
measured here speaks to a merge-heavy reconstruction.

## Reproducing

```
python3 -I mfas_code/robust.py mfas_data/worm_graph_w2.csv certificates/celegans_min2_cycles.txt
python3 -I mfas_code/robust.py mfas_data/larva_graph.csv certificates/larva_cycles.txt
python3 -I mfas_code/robust.py mfas_data/graph.csv runs/fw_cycles_full.txt --trials 2
python3 -I mfas_code/robust.py mfas_data/hemibrain_graph.csv certificates/hemibrain_cycles.txt
```

The hemibrain packing was re-run on 30 November 2026 to settle a 18.94% /
18.96% disagreement between the papers and the supporting documents. Three
1800 s runs with different search parameters landed at 18.956%, 18.958% and
18.920%; the best is stored and verified, and the papers now carry 18.96%.
All three are above the two earlier runs, so the disagreement was slack in a
time-truncated search rather than a mistake in either number.
