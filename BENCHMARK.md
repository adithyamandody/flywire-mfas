# Does the solver generalise, or is it tuned to one graph? (29 November 2026)

Everything in this repo has been measured on connectomes. That leaves an
obvious question unanswered: is the solver actually good at the linear
ordering problem, or is it fitted to one instance that nobody else runs?

LOLIB is the standard benchmark library for this problem. Its IO set — 49
real-world instances built from economic input-output tables — ships
**proven optima**, not best-known values. That allows two measurements the
connectome work cannot make:

- how close the **search** gets to a known optimum, on instances nobody
  tuned it for;
- how much slack the **bound** has when the true answer is known.

The second has never been measurable here. On FlyWire the bound is all we
have, so its looseness is unknown by construction.

`mfas_code/lolib_bench.py` runs both, five seconds per instance.

## Result

| | |
|---|---|
| usable instances | 40 |
| reached the proven optimum | **40 of 40** |
| mean gap below optimum | 0.0000% |
| **mean bound slack above optimum** | **0.16%** |

Five seconds each, on the same pipeline used for the connectomes, with no
per-instance tuning.

**The bound is the interesting number.** Against a known optimum it is
within 0.16% on average — tight enough to be useful as a stopping rule.
That contrasts sharply with FlyWire, where the gap between our ordering and
our bound is 2.15 points, around 2.5%. The bound is not uniformly loose: it is
tight on these dense n≈50 matrices and loose on a sparse 136,648-node graph.
Whatever is costing us on FlyWire is a property of that graph's structure,
not of the method in general.

## What this does and does not show

It shows the solver is **sound and general** rather than fitted: it finds
proven optima on instances from a different field, written decades earlier,
without adjustment.

It does **not** show the solver is strong at scale. These instances are
n = 44–60. Modern heuristics solve the IO set routinely, so matching every
optimum is table stakes for a competent solver rather than a distinguishing
result. The FlyWire instance is three orders of magnitude larger and is
where the method was actually developed.

## Nine instances are excluded, and the reason is a bug worth recording

Nine of the 49 matrices contain negative entries. The first version of the
harness dropped them with a `> 0` filter, which inflated the total weight
and made the objective incomparable.

The failure mode is the instructive part. On six of those nine, the
corrupted run produced a plausible result — at or below the published
optimum — and would have been reported as a pass. Only on three did it
produce something impossible: a score *above* a proven optimum, by exactly
the sum of the dropped negative entries (+75, +56, +20). That impossibility
is what exposed it.

Had the harness only asked "did we match the optimum?", it would have
reported 49 of 49 with nine of them silently wrong.

The harness now detects negative entries and skips those instances, because
the sifting gains and the cycle-packing bound both assume non-negative
weights. Supporting them properly is a separate piece of work.
