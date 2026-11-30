# Equal-effort orderings

These are the orderings behind the **real** columns of the null-model
comparison in `NULLMODEL.md` and §3 of `RECURRENCE_PAPER.md`. They are not
our best orderings. They exist because that comparison is only meaningful if
the real graph and its degree-preserving nulls are solved by the same solver,
from the same initialiser, under the same time budget — so the real graphs
were re-run through the null pipeline rather than reusing the better
orderings in the repository root.

| file | graph | backward weight | of total | repo-root ordering |
|---|---|---:|---:|---|
| `larva_parity.csv` | `mfas_data/larva_graph.csv` | 39,213 | **13.06%** | 39,340 (13.11%) |
| `hemibrain_parity.csv` | `mfas_data/hemibrain_graph.csv` | 2,614,328 | **20.84%** | 2,617,466 (20.87%) |
| `flywire_parity.csv` | `mfas_data/graph.csv` | 6,478,433 | **15.46%** | 6,360,565 (15.18%) |

Check any of them:

```
python3 -I mfas_code/score.py mfas_data/hemibrain_graph.csv parity/hemibrain_parity.csv
```

Two of the three happen to be *better* than the repo-root ordering, by 0.05
and 0.03 points. They were not promoted, because the biology in `LARVA.md`,
`HEMIBRAIN.md` and `PAPER.md` is computed from the root orderings and the
class-relative rates there are quoted against those orderings' own brain-wide
backward rates. Swapping the files would silently desynchronise those tables
for a difference of a few hundredths of a point. So the headline brackets use
the root orderings and this directory carries the equal-effort ones, which is
also how the FlyWire row has always been reported (15.18% headline, 15.46% at
equal effort).

The *C. elegans* ordering is the same in both roles: `worm_solution_min2.csv`
achieves 262 backward, which equals the certified floor, so there is nothing
left for a longer run to find.

The rewired null graphs themselves are not kept — `NULLMODEL.md` gives the
`rewire.py` recipe and the seeds.
