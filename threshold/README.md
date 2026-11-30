# The synapse threshold moves the real/null ratio, and twice it moves the sign

The three whole-animal *C. elegans* connectomes re-measured at ≥3 and ≥5
synapses as well as the ≥2 used everywhere else, with the degree-preserving
nulls **rebuilt from each thinned graph** rather than carried over, and the
same solver and packing budget throughout. Five nulls per graph.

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

Orderings and packings for the six new graphs. The ≥2 graphs are the ones
already in `certificates/` and at the repository root.

| file | floor | ceiling | |
|---|---:|---:|---|
| `white_3_ord.csv`, `white_3_cycles.txt` | 156 / 5,957 (**2.619%**) | 156 | exact, 38 cycles |
| `white_5_ord.csv`, `white_5_cycles.txt` | 84 / 4,624 (**1.817%**) | 84 | exact, 14 cycles |
| `herm_3_ord.csv`, `herm_3_cycles.txt` | 586 / 8,718 (6.722%) | 589 (6.756%) | 138 cycles |
| `herm_5_ord.csv`, `herm_5_cycles.txt` | 314 / 6,657 (**4.717%**) | 314 | exact, 43 cycles |
| `male_3_ord.csv`, `male_3_cycles.txt` | 1,041 / 9,711 (10.720%) | 1,055 (10.864%) | 205 cycles |
| `male_5_ord.csv`, `male_5_cycles.txt` | 678 / 7,747 (**8.752%**) | 678 | exact, 77 cycles |

Rebuild a graph and check it:

```
python3 -I mfas_code/thin.py mfas_data/cook_male_w2.csv 5 mfas_data/male_5.csv
python3 -I mfas_code/score.py mfas_data/male_5.csv threshold/male_5_ord.csv
python3 -I mfas_code/check_bound.py mfas_data/male_5.csv threshold/male_5_cycles.txt
```

**These percentages are of a thinned total.** Raising the threshold changes
the denominator and the density together, so a row is comparable with the
other rows of its own column and with its own counterparts across the sweep,
never with a figure from a differently thresholded graph.
