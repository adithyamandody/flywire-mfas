# The *C. elegans* developmental series

Orderings and cycle packings for the nine graphs of `DEVELOPMENT.md` and for
the ten thinned graphs of its matched-density control. Each ordering proves
its graph's ceiling; each packing proves its floor.

| file | graph | cells | backward | of total | |
|---|---|---:|---:|---:|---|
| `wv1_ord.csv` | `mfas_data/wv1_w2.csv` | 149 | 55 | 844 (**6.517%**) | exact |
| `wv2_ord.csv` | `mfas_data/wv2_w2.csv` | 168 | 86 | 1,360 (**6.324%**) | exact |
| `wv3_ord.csv` | `mfas_data/wv3_w2.csv` | 176 | 110 | 1,621 (**6.786%**) | exact |
| `wv4_ord.csv` | `mfas_data/wv4_w2.csv` | 184 | 183 | 2,243 (**8.159%**) | exact |
| `wv5_ord.csv` | `mfas_data/wv5_w2.csv` | 198 | 243 | 3,386 (**7.177%**) | exact |
| `wv6_ord.csv` | `mfas_data/wv6_w2.csv` | 209 | 245 | 3,805 (**6.439%**) | exact |
| `wv7_ord.csv` | `mfas_data/wv7_w2.csv` | 216 | 494 | 6,491 (7.611%) | floor 491 |
| `wv8_ord.csv` | `mfas_data/wv8_w2.csv` | 215 | 603 | 7,036 (**8.570%**) | exact |
| `n2u_ord.csv` | `mfas_data/n2u_w2.csv` | 212 | 145 | 3,828 (**3.788%**) | exact |

"Exact" means the cycle packing in `certificates/` forces precisely what the
ordering achieves, so the quantity is known rather than bracketed. Eight of
the nine are. Only `wv7` has a gap, of three units out of 6,491.

Check any of them:

```
python3 -I mfas_code/score.py mfas_data/wv8_w2.csv development/wv8_ord.csv
python3 -I mfas_code/check_bound.py mfas_data/wv8_w2.csv \
    development/certificates/wv8_cycles.txt
```

## `control/` — the matched-density control

The two ~50 h adults re-measured at synapse thresholds 3 to 7, which puts
each at the density of a younger brain. `t7_5` is dataset 7 at ≥5 synapses.
These test whether a graph of that density from this reconstruction sits
above its null; §3.4 of `RECURRENCE_PAPER.md` says what the answer did to the
developmental reading.

| file | cells | conns/cell | backward | of total | real/null |
|---|---:|---:|---:|---:|---:|
| `t7_3_ord.csv` | 212 | 3.98 | 374 | 5,723 (**6.535%**) | 1.141 |
| `t7_4_ord.csv` | 203 | 3.24 | 313 | 5,165 (**6.060%**) | 1.499 |
| `t7_5_ord.csv` | 197 | 2.62 | 280 | 4,601 (**6.086%**) | 1.454 |
| `t7_6_ord.csv` | 186 | 2.14 | 230 | 4,011 (**5.734%**) | **1.969** |
| `t7_7_ord.csv` | 173 | 1.84 | 176 | 3,537 (**4.976%**) | 1.905 |
| `t8_3_ord.csv` | 212 | 4.10 | 480 | 6,270 (**7.656%**) | 1.308 |
| `t8_4_ord.csv` | 207 | 3.26 | 414 | 5,685 (**7.282%**) | 1.507 |
| `t8_5_ord.csv` | 201 | 2.78 | 378 | 5,225 (**7.234%**) | 1.752 |
| `t8_6_ord.csv` | 189 | 2.42 | 333 | 4,715 (**7.063%**) | 1.699 |
| `t8_7_ord.csv` | 176 | 2.10 | 291 | 4,187 (**6.950%**) | 2.103 |

**All ten are exact and all ten are proved above their nulls.** Floor meets
ceiling in every one, so none of these ratios depends on how hard the solver
was run on the real side.

The graphs themselves are not stored — `mfas_data/` is generated — but any of
them is one command away:

```
python3 -I mfas_code/build_witvliet.py witvliet_2020_8.json \
    mfas_data/t8_5.csv mfas_data/t8_5_ann.tsv 5
```

**These percentages are of a thinned total.** Raising the threshold changes
both the denominator and the density, so each row is comparable with the
others in this table and with the young brain of matching density, never with
a whole-animal figure.
