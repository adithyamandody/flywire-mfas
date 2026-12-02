# The synapse threshold moves the real/null ratio — and density sets it within a connectome, not between connectomes

Four connectomes re-measured across a range of synapse thresholds, with the
degree-preserving nulls **rebuilt from each thinned graph** rather than
carried over, and the same solver and packing budget on real and null within
each row. Five nulls per graph, fourteen real graphs, eighty-four graphs in
all.

Two separate runs are reported here. The three whole-animal *C. elegans*
connectomes were swept at ≥2, ≥3 and ≥5 synapses with a 20 s × 3 solve. The
larva was swept at ≥2, ≥3, ≥5, ≥10 and ≥12 with a 600 s × 2 solve and 120 s
packings at depths 5, 6 and 8 — the budget `NULLMODEL.md` fixes for that
graph. Parity holds **within** a row, which is what each ratio needs; the two
runs' budgets are not matched to each other, and the matched-density section
below says what that costs.

## The three whole animals

| real/null | ≥2 | ≥3 | ≥5 | move |
|---|---:|---:|---:|---:|
| White 1986 hermaphrodite | **0.625** proved below | **0.712** proved below | 1.111 | +0.486 |
| Cook 2019 hermaphrodite | 0.872 | 0.921 | **1.431** proved above | +0.559 |
| Cook 2019 male | **1.252** proved above | **1.446** proved above | **2.159** proved above | +0.908 |

**The ≥2 column is this sweep's own baseline, not the published figure.**
Each of the nine graphs here, thresholds included, got a fresh set of five
nulls and a fresh 20 s × 3 solve, so that every column is produced the same
way and the comparison across a row means something. Two of the three ≥2
ratios land on the published ones (Cook hermaphrodite 0.872 against 0.87,
male 1.252 against 1.25). The White hermaphrodite reads 0.625 here against
0.64 in `RECURRENCE_PAPER.md` §3.3, because this run's five nulls averaged
6.124% where that run's averaged 5.93%, and because an equal-effort re-solve
of the real graph found 263 units backward where the published ordering holds
262. Both are 0.02 effects of the draw and the budget, well inside the 0.116
individual-variation floor in `DEVELOPMENT.md`. Nothing here corrects §3.3;
see `parity/README.md` for why the two kinds of number are kept apart.

**Every row rises and two change what they say.** The White hermaphrodite is
certified *below* its null at ≥2 and ≥3 and is not below it at ≥5 — its nulls
there run 1.04–2.38%, so 1.111 is the result disappearing rather than
reversing. Cook's hermaphrodite reverses outright, from 0.872 to a proved
1.431.

The raw values fall over the same range, as they always do — White 3.825% →
2.619% → 1.817%, the male 12.327% → 10.864% → 8.752% — so it is not that the
connectomes become more recurrent. It is that their nulls become *much* less
recurrent. A thinned random graph runs out of cycles; a thinned real graph
keeps its reciprocated pairs, which are a 2-cycle each. The ratio is a slow
decline divided by a collapse.

| | ≥2 | ≥3 | ≥5 |
|---|---:|---:|---:|
| White, null ceiling | 6.124% | 3.676% | 1.635% |
| Cook herm, null ceiling | 9.918% | 7.332% | 3.296% |
| Cook male, null ceiling | 9.849% | 7.511% | 4.053% |

## The larva, swept four times as far

Added 1 December 2026. The *Drosophila* larva starts at 20.01 connections
per cell, five times the densest worm here, so the three worm thresholds
barely move it. It was taken to ≥10 and ≥12 to reach the worms' density
range.

| larva | cells | conns/cell | real floor | real ceiling | null ceiling mean [min–max] | real/null |
|---|---:|---:|---:|---:|---:|---:|
| ≥2 | 2,923 | 20.01 | 11.791% | 13.135% | 19.463% [19.39–19.52] | 0.675 |
| ≥3 | 2,873 | 13.35 | 10.000% | 11.160% | 17.242% [17.14–17.33] | 0.647 |
| ≥5 | 2,742 | 7.49 | 7.265% | 8.188% | 13.158% [13.05–13.32] | **0.622** |
| ≥10 | 2,199 | 3.06 | 3.665% | 4.240% | 5.831% [5.65–5.98] | 0.727 |
| ≥12 | 1,911 | 2.44 | 2.866% | 3.267% | 3.860% [3.52–4.10] | **0.846** |

**The larva moves, but late and a quarter as far.** Over the three
thresholds the worms were swept at, it falls 0.675 → 0.622, a move of −0.053
that is well inside the 0.116 noise floor and should be read as flat. It
turns upward only below about 3 connections per cell, and from its minimum
to ≥12 it rises +0.224, which is nearly twice that floor. The worms over
their own sweeps moved +0.486, +0.559 and +0.908.

So the threshold effect is real in the larva too, and the first report of
this sweep — made before ≥12 was run — called the larva flat on the strength
of four thresholds that stopped one step short of where it turns. **No larva
point in this table is proved in either direction.** The ≥12 bracket is
0.699 … 1.422, straddling 1, against six proved rows among the worms.

The larva also pays more for its sparsity: at ≥12 it keeps 1,911 of 2,923
cells, 65%, where the worms keep 84–89% at ≥5. Nearly a third of the
larva's cells are gone from the row that matters most below.

## What carries the real graph's floor

A reciprocated pair is a 2-cycle, and a set of distinct reciprocated pairs is
a valid cycle packing all by itself — edge-disjoint by construction, forcing
`min(w_ab, w_ba)` backward per pair. That packing needs no search. Measuring
it against the certified floor says how much of a connectome's irreducible
recurrence is nothing but reciprocity:

| share of the certified floor supplied by reciprocal pairs alone | at ≥2 | at its sparsest |
|---|---:|---:|
| White 1986 hermaphrodite | 84% | 80% (≥5) |
| Cook 2019 hermaphrodite | 85% | **94%** (≥5) |
| Cook 2019 male | 87% | **93%** (≥5) |
| larva | **55%** | **76%** (≥12) |

The larva's five thresholds run 55%, 55%, 55%, 65%, 76%: flat while the
worms' range is far above, then climbing once thinning bites.

**This is the quantity that governs how far a connectome's ratio moves, and
it is a property of the connectome.** In *C. elegans* the floor is already
almost entirely reciprocity, 80–94%, so thinning takes almost nothing from
it while the null collapses, and the ratio climbs steeply. The larva holds
nearly half its floor in longer cycles, which die along with the null's, so
its ratio barely moves until thinning has pushed its own share up from 55%
to 76%.

An earlier version of this file, and of §3.4 and §3.5 of the paper, gave the
mechanism as the *excess* of reciprocated weight over the null — six to eight
times at every density. That excess is real but it predicts nothing. The
larva carries the largest excess of any graph here, 12.5 to 15.1 times its
nulls at every threshold, and moves least. The share of the floor, not the
ratio to the null, is what tracks the movement.

### Reciprocity alone proves four of these graphs above their nulls

Because the reciprocal-pair packing is a certified lower bound on the real
graph, and an exhibited ordering of a null is a certified upper bound on it,
the quotient is a **certified lower bound on the real/null ratio** that uses
no cycle search and no solver on the real side at all:

| | reciprocal pairs | worst null ceiling | certified ratio ≥ | equal-effort ratio |
|---|---:|---:|---:|---:|
| Cook male ≥2 | 10.615% | 10.000% | **1.062** | 1.252 |
| Cook male ≥3 | 9.546% | 8.520% | **1.120** | 1.446 |
| Cook male ≥5 | 8.119% | 4.540% | **1.788** | 2.159 |
| Cook herm ≥5 | 4.416% | 4.060% | **1.088** | 1.431 |

Four graphs are above their nulls on the strength of their reciprocated
pairs and nothing else. For the Cook male this holds at every threshold
tested. No other graph here reaches 1 by this route — the larva's best is
0.528 at ≥12 — and the bound is loose where the floor is not mostly
reciprocity, so a graph failing it is not thereby below its null.

## At matched density the ratio is not determined by density

Thinning changes density, so a sweep lets two connectomes be compared at the
same connections per cell. Three pairs in this sweep match within 5%:

| | density | ratio | | density | ratio | difference |
|---|---:|---:|---|---:|---:|---:|
| larva ≥10 | 3.06 | 0.727 | White herm ≥3 | 3.05 | 0.712 | **+0.015** |
| larva ≥12 | 2.44 | 0.846 | Cook herm ≥5 | 2.38 | 1.431 | **+0.585** |
| White herm ≥2 | 4.44 | 0.625 | Cook male ≥3 | 4.34 | 1.446 | **+0.821** |

One pair agrees to within a tenth of the noise floor. The other two differ
by five and seven times it. All fourteen graphs are plotted in
`figures/fig7_density.svg`, drawn from `figures/density.tsv` by
`mfas_code/fig_density.py`; every line in it rises to the left, and no two
lines coincide. Taking the whole band between 2.3 and 3.1
connections per cell, five graphs sit in it and their ratios run **0.712 to
2.159 — a threefold spread at one density**, twelve times the floor set by
two genetically identical worms.

**And the two density trends have opposite sign.** `NULLMODEL.md` noted that
the four original systems are monotone in density — worm 0.64, larva 0.67,
FlyWire 0.79, hemibrain 0.90 at 4.4, 20.0, 41.4 and 81.2 connections per cell
— the denser the system, the closer to its null. Within a connectome the
sweep runs the other way: make a graph sparser and its ratio *rises*, in all
four here. A single density mechanism cannot produce both, so the
cross-system ordering is not a density artefact.

That is the one thing in this sweep that cuts in the paper's favour, and it
is worth being plain about how far it goes. It removes density as the
explanation of §3.3's ordering. It does not install biology in its place,
because reconstruction is confounded with species in every one of these
pairs: the same animal rescored thirty-three years apart moves 0.296 at a
10% density mismatch (White ≥2 at 0.625 against Cook herm ≥3 at 0.921), which
is half the cross-phylum difference in the middle row. And the two sweeps
behind these pairs used different solver budgets — a larva ceiling carries up
to 0.4 points of slack where Cook's hermaphrodite at ≥5 meets its floor
exactly, which if anything widens the middle row rather than creating it,
since a better larva ordering would lower its ratio further.

## What survives

| male − hermaphrodite | ≥2 | ≥3 | ≥5 |
|---|---:|---:|---:|
| difference in ratio | +0.380 | +0.525 | +0.728 |

**The matched comparison keeps its sign at every threshold and grows.** Both
sexes come from one laboratory, one method and one study, and both are cut at
the same place, so whatever the threshold does to a connectome's ratio it
does to both of theirs. That is the difference between a number that travels
and one that does not, and it is why `WORM_SEXES.md` reports the sex result
and this repository no longer reports any absolute ratio as a property of an
animal.

## Files

Orderings and packings for the ten new graphs. The ≥2 graphs are the ones
already in `certificates/` and at the repository root.

| file | floor | ceiling | |
|---|---:|---:|---|
| `white_3_ord.csv`, `white_3_cycles.txt` | 156 / 5,957 (**2.619%**) | 156 | exact, 38 cycles |
| `white_5_ord.csv`, `white_5_cycles.txt` | 84 / 4,624 (**1.817%**) | 84 | exact, 14 cycles |
| `herm_3_ord.csv`, `herm_3_cycles.txt` | 586 / 8,718 (6.722%) | 589 (6.756%) | 138 cycles |
| `herm_5_ord.csv`, `herm_5_cycles.txt` | 314 / 6,657 (**4.717%**) | 314 | exact, 43 cycles |
| `male_3_ord.csv`, `male_3_cycles.txt` | 1,041 / 9,711 (10.720%) | 1,055 (10.864%) | 205 cycles |
| `male_5_ord.csv`, `male_5_cycles.txt` | 678 / 7,747 (**8.752%**) | 678 | exact, 77 cycles |
| `larva_3_ord.csv`, `larva_3_cycles.txt` | 25,988 / 259,889 (10.000%) | 29,004 (11.160%) | 8,056 cycles |
| `larva_5_ord.csv`, `larva_5_cycles.txt` | 14,504 / 199,635 (7.265%) | 16,346 (8.188%) | 2,913 cycles |
| `larva_10_ord.csv`, `larva_10_cycles.txt` | 4,069 / 111,034 (3.665%) | 4,708 (4.240%) | 403 cycles |
| `larva_12_ord.csv`, `larva_12_cycles.txt` | 2,560 / 89,327 (**2.866%**) | 2,918 (3.267%) | 186 cycles |

The larva's packing at ≥12 is 186 cycles of which **101 are 2-cycles** — one
for every reciprocated pair in the graph — against 282 to 333 cycles in its
nulls' packings, only 3 to 12 of them 2-cycles. The mechanism above is
visible in the certificate files themselves.

Rebuild a graph and check it:

```
python3 -I mfas_code/thin.py mfas_data/cook_male_w2.csv 5 mfas_data/male_5.csv
python3 -I mfas_code/score.py mfas_data/male_5.csv threshold/male_5_ord.csv
python3 -I mfas_code/check_bound.py mfas_data/male_5.csv threshold/male_5_cycles.txt
```

```
python3 -I mfas_code/thin.py mfas_data/larva_graph.csv 12 larva_12.csv
python3 -I mfas_code/score.py larva_12.csv threshold/larva_12_ord.csv
python3 -I mfas_code/check_bound.py larva_12.csv threshold/larva_12_cycles.txt
python3 -I mfas_code/rewire.py larva_12.csv null1.csv --seed 1
```

All ten packings were re-verified against freshly thinned graphs with zero
invalid cycles and zero over-used connections.

**These percentages are of a thinned total.** Raising the threshold changes
the denominator and the density together, so a row is comparable with the
other rows of its own column and with its own counterparts across the sweep,
never with a figure from a differently thresholded graph.

---

# Nine tenths of this was the null model

*2 December 2026*

Every ratio above compares a thinned connectome with a degree-preserving
rewiring, which destroys reciprocity. The share-of-floor table above says
reciprocal pairs supply 80–94% of these graphs' certified floors, so the null
was missing almost exactly the structure that generates the quantity. A null
that holds the reciprocal-pair count and the total reciprocated weight fixed
(`rewire.py --keep-reciprocity`, see `WORM_SEXES.md`) was run on the four
rows above that read 1.1 or higher, at this sweep's own budget — `solve` 20 s
× 3 seeds, `bound3c 45 6` — every packing verified, 0 invalid cycles and 0
over-used connections across all 24.

| | old null | **new null** | | |
|---|---:|---:|---|---|
| White 1986 herm, ≥5 | 1.111 | **0.769** | proved below | margin 9 |
| Cook 2019 herm, ≥5 | **1.431** proved above | **0.751** | proved below | margin 51 |
| Cook 2019 male, ≥3 | **1.446** proved above | **0.919** | not proved | |
| Cook 2019 male, ≥5 | **2.159** proved above | **0.980** | not proved | |

**All four fall below 1.** The three that were certified *above* their nulls
are not above them any more; two of the four are now certified below, and the
male's two rows sit just under chance with brackets that do not settle the
direction. Combined with the ten whole graphs in `WORM_SEXES.md` and
`DEVELOPMENT.md`, **no graph anywhere in this project is above its null** once
the null is allowed to keep its reciprocity.

## The threshold effect is real, and it is a tenth of what this file reported

| | ≥2 | ≥3 | ≥5 | move |
|---|---:|---:|---:|---:|
| Cook herm, old null | 0.872 | 0.921 | 1.431 | **+0.559** |
| **Cook herm, new null** | **0.690** | — | **0.751** | **+0.061** |
| Cook male, old null | 1.252 | 1.446 | 2.159 | **+0.908** |
| **Cook male, new null** | **0.893** | **0.919** | **0.980** | **+0.087** |

**89% and 90% of the threshold movement was the null losing its
reciprocity**, not the real graph gaining anything. "Every row rises" is the
headline of this file and it survives — the male still climbs monotonically,
0.893 → 0.919 → 0.980 — but at a tenth the size, and against the 0.030
individual-variation floor those residual rises are 2.0× and 2.9×. Real,
marginal, and no longer the dominant effect in the table.

This was predicted before the run, and the prediction was half wrong. The
mechanism this file gives for the threshold effect is that a thinned random
graph runs out of cycles faster than a thinned real graph runs out of
reciprocity. A null that keeps the reciprocity cannot run out of 2-cycles, so
the effect should have vanished. It did not: roughly a tenth of it is
something else, presumably the longer cycles a denser null can still form and
a thinned one cannot. The mechanism is most of the story, not all of it.

## Reciprocity alone no longer proves anything

The section above headed *"Reciprocity alone proves four of these graphs above
their nulls"* is **withdrawn**. Its argument compares a packing of the real
graph's reciprocal pairs against the exhibited ceilings of nulls that have
almost no reciprocal pairs, giving certified ratios of 1.062, 1.088, 1.120
and 1.788. Against a null built with the *same* reciprocal pairs that
argument cannot run at all: both sides hold the same 2-cycles, and the
comparison is empty. Those four bounds are properties of the old null and not
of the animals, and they should not be quoted.

What the quantity still measures is real and worth keeping: the share of a
connectome's certified floor that reciprocal pairs supply unaided, 80–94%
here and 55–76% in the larva. That number explains *why* the old null's
ratios moved so far with threshold. It is no longer evidence that any graph
exceeds chance.

## Not re-run

White ≥2 and ≥3, Cook hermaphrodite ≥3, and the whole larva sweep. None of
them is an above-null claim — every one reads below 1 under the old null and
the new null moves graphs down, not up — so nothing here rests on them. The
larva in particular would need its own 600 s × 2 budget to stay at parity.
