# Restricted-graph orderings

The four orderings behind the two controls in `WORM_SEXES.md` and §4 of
`RECURRENCE_PAPER.md`. Each is the best ordering found for a connectome cut
down to a shared cell set, and each proves that graph's ceiling.

| file | graph | cells | backward | of total |
|---|---|---:|---:|---:|
| `rc_white_ord.csv` | `mfas_data/rc_white.csv` | 273 | 238 | 4,951 (**4.81%**) |
| `rc_cook_ord.csv` | `mfas_data/rc_cook.csv` | 273 | 856 | 8,570 (**9.99%**) |
| `sc_herm_ord.csv` | `mfas_data/sc_herm.csv` | 210 | 745 | 6,947 (**10.72%**) |
| `sc_male_ord.csv` | `mfas_data/sc_male.csv` | 209 | 388 | 4,733 (**8.20%**) |

`rc_` is the **reconstruction control**: the White 1986 and Cook 2019
hermaphrodites cut to the 273 cells both contain. `sc_` is the **sex
control**: the Cook hermaphrodite and male cut to the 210 cells both
contain. The cell lists are in `cellsets/`, the graphs are rebuilt by
`mfas_code/restrict.py`, and the two floors that matter are certified in
`certificates/` (`white_shared_cycles.txt`, `cook_male_shared_cycles.txt`).

Check any of them:

```
python3 -I mfas_code/score.py mfas_data/sc_male.csv controls/sc_male_ord.csv
```

**These percentages are of a restricted total.** Cutting a connectome to a
shared cell set changes both its denominator and its density, so each figure
is comparable with its own counterpart in the same control and with nothing
else — never with a whole-animal number. That is why `rc_white` reads 4.81%
where the whole White hermaphrodite reads 3.81%: the restriction drops the
lumped `LEGACYBODYWALLMUSCLES` node and 1,924 units of weight with it.
