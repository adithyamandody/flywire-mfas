# What the leaderboard files tell us (15 Nov 2026)

None of the top five (Westfall, de Polavieja, Denoual, Hassan, Burton) has
published code, a paper or a method write-up. The challenge page does post
each entry's submission file, so we downloaded #1 and #2 and compared them
with ours. The files themselves are not in this repo (`lb_data/` is
gitignored): they are other people's work.

**Policy: we use posted files for analysis only.** We do not start our search
from them or submit anything derived from them.

Tools: `mfas_code/compare.py` (how different are two orders, and in what
shape) and `mfas_code/compare2.py` (where the differences sit).

## 1. Both files score exactly as claimed

Our independent scorer gives 35,544,233 (#1) and 35,543,204 (#2).

## 2. #1 and #2 are almost the same ordering

| | #2 vs #1 | ours vs #1 |
|---|---|---|
| synapse weight that points the other way | 0.16% | 4.18% |
| rank correlation (Spearman) | 0.997 | 0.836 |
| median distance a neuron sits from its #1 position | 152 | 8,262 |

Two independent methods almost never land this close, so #1 and #2 very
likely share an ancestor: one built on the other, or both on an earlier
posted file. Our ordering is in a different region of the search space.

## 3. The leader's file is not polished the way ours is

- Single-neuron sifting finds **zero** improving moves on it, the same as on
  ours.
- Our tabu ILS, started from it, finds +111 to +172 in 3 minutes per core.
  On our own file the same search now finds roughly +15 per core per 4
  minutes. Their solution came from a different kind of search, and their
  lead comes from a better global layout, not from finer local polish.
  (Those polished copies were deleted and never used.)

## 4. The difference is global, spread out, and centred on hub neurons

- Only 4,355 neurons (3%) are already in #1's relative order. The rest are
  re-interleaved **one at a time**: 95.5% of the moved neurons move alone.
  The diff is not made of blocks, which matches our earlier negative result
  on block moves.
- The broad flow agrees (our first 5% sits in their first ~5%, our last 5%
  in their last ~5%). But big slices of our middle are placed much earlier by
  them: for our 60–65% band, the 10th percentile of their position is 16.8%.
- Half of the flipped synapse weight touches just 5,054 neurons (3.7%). These
  are hubs: median degree 198 vs 52 for everyone else. The top 20 have 4,000
  to 8,000 connections each, and #1 puts some of them tens of percent away from
  where we put them (one sits at 99.6% in ours, 57.9% in theirs).

## What this means for us

The 97,584 gap is not something more polishing will close. Our pipeline
fixes the global layout early (relaxation, then local search), and every hour
after that refines the same basin. The leaders' basin differs mainly in where
the hub neurons sit and how everything else interleaves around them. A single
hub can't be moved on its own, because thousands of partners pin it in place.

Ideas this suggests:

1. **Hub moves** (tested 15 Nov, **works**): a hub plus its strongest
   wrong-side partners, moved together, gained up to +7,711 per core in 5
   minutes against +16 for the old search. A hub moved alone gained nothing.
   See the README.
2. **Better starting layouts**: several relaxation restarts that differ in
   how hubs are treated, judged after a short ILS, not by raw score.
3. **TopoShuffle** (from the Rocket-Crane paper; tested 15 Nov, **works**):
   a random re-sort that keeps every forward edge forward, used as a kick
   that never lowers the score. After hub moves had stalled (+13 per core in
   10 minutes), whole-order shuffles gained +5,953. See the README.

---

# The 26 Nov entries (checked 27 Nov 2026)

Both top entries were posted on 26 November: ours at 35,551,497 (first) and
Jean-René Denoual's at 35,544,474 (second). Denoual's file was downloaded
and scored independently: it is exactly 35,544,474, as claimed. Still no
code, paper or method write-up from anyone in the top five.

## 1. The new #2 is the old #1 with 241 added

Denoual's 26 November file against Westfall's 8 November file:

| | weight |
|---|---|
| forward in both | 35,521,224 |
| forward only in Denoual | 23,250 |
| forward only in Westfall | 23,009 |
| net | **+241** |

They disagree on 0.06% of the graph. The new second place is Westfall's
ordering polished by 241 weight, which settles the question left open on
15 November: the top of the leaderboard is one lineage, not several methods
converging. There is no new method in this file to learn from.

## 2. Ours against theirs is an even split that we win narrowly

| | weight |
|---|---|
| forward in both | 34,733,434 |
| forward only in ours | 818,135 |
| forward only in theirs | 811,040 |
| backward in both | 5,549,532 |
| net | **+7,095** |

1.63M of weight is contested and we take 50.2% of it. **They capture
811,040 that we do not** — 1.9% of the whole graph. The same neurons head
both win lists (Li30, Li32, APL, Am1, Sm42, LT33, LHCENT3), so the two
searches are not disagreeing about the brain in general; they are making
opposite choices about where to put the same few thousand optic-lobe
interneurons, and each choice pays off somewhere.

## 3. Our own search has stopped exploring

All ten islands from the 19 November overnight run score 35,551,569, and
`split.py` finds **zero** disagreeing weight between any of them and
`best_solution.csv`. They are the same ordering. We have no second basin of
our own to compare against.

## What this is worth, and what we will not do

The file is not usable and would not help if it were: it is Westfall + 241.
The policy is unchanged — posted files are read for analysis and never used
as a starting point, and nothing derived from one is submitted.

The diagnostic is the real result, and it is a pointed one. An unrelated
search holds 811k of weight that ours misses, while ours has collapsed to a
single point and now gains about 15 per core per 4 minutes. Taken together
those say the remaining headroom is in **exploration, not polish**, and that
our island scheme defeats itself: islands that merge back together converge
to one answer and lose the diversity that made them worth running.

The experiment that follows, entirely on our own data: several runs from
genuinely different starting layouts — different SpringRank seeds, different
relaxation parameters, TopoShuffle-randomised starts — kept strictly apart
with no merging, each polished independently, and compared with `split.py`.
If two of our own runs disagree on hundreds of thousands of weight the way
ours and theirs do, the basin is not unique and a better one may be
reachable. If they all collapse to 35,551,569 again, the layout our pipeline
finds is forced, and the gap to the ceiling is not something this
search will close. *(That ceiling read 90.24% when this was written. The
packing behind it had timed out; the verified ceiling is 86.979%, so the gap
is 2.15 points rather than 5.4 — see `BOUND.md`.)*

---

# Overtaken, 28 Nov 2026 (checked 1 Dec)

The improved ordering was sent and posted on **27 November at 35,551,576**,
which put the board and both papers on the same number for the first time.
It held the top for one day.

| submitted | name | forward weight | |
|---|---|---|---|
| 2026-11-28 | Aram Kim | **35,551,937** | 84.8249% |
| 2026-11-27 | Adithya Mandody | 35,551,576 | 84.8241% |
| 2026-11-26 | Jean-René Denoual | 35,544,474 | 84.807% |

The margin is **361 weight — 0.00086% of the graph.** For scale, our own
search now yields roughly 15 per core per 4 minutes once a basin is
exhausted (§3 above, and `DIVERSITY.md`), so 361 is about a core-day of
polish, or one better basin.

**Aram Kim is a new name on this board**, not one of the five lineages
analysed on 15 November, and there is still no code, paper or method
write-up from anyone above the Bader entry. The file was downloaded on
1 December and compared. Our independent scorer gives **exactly 35,551,937**,
as claimed.

## There are now two lineages, and Kim is in ours

The measure that separated lineages on 15 November is the share of all
synapse weight whose direction differs between two orderings:

| pair | weight flipping direction | Spearman |
|---|---|---|
| Denoual vs Westfall (15 Nov) | 0.16% | 0.997 |
| **Kim vs ours** | **0.11%** | **0.852** |
| ours vs Westfall | 3.88% | 0.836 |
| Kim vs Westfall | 3.89% | — |
| Kim vs Denoual | 3.89% | 0.779 |

Kim's ordering agrees with ours about which way the edges run more tightly
than Denoual's agrees with Westfall's, and it is exactly as far from the
Westfall/Denoual layout as ours is. The top of the board is **two** regions
of the search space, not one: Westfall → Denoual, and ours ↔ Kim.

## But it is not our file polished

Being a lightly-polished copy leaves a positional fingerprint, and Denoual
vs Westfall has one: a neuron sits a median of **152** places from where the
parent put it, Spearman 0.997. Kim vs ours has no such fingerprint — median
displacement **5,660**, Spearman 0.852, and 81.8% of neurons must move. The
two files satisfy nearly the same score-relevant constraints while placing
the neurons that do not constrain each other quite differently.

So the honest statement is narrow. **Kim's solution sits in the same basin
as ours by the only measure that bears on score, and is not a light polish
of our posted file.** Our 35,551,576 was posted on 27 November and Kim's
entry is dated 28 November, so a seeded search was possible in the time; the
positional evidence is not what seeding looks like, and nothing here
separates a heavy re-search from our file from an independent arrival at an
equivalent optimum. We are not in a position to say which, and it does not
matter to anything this repository claims.

## The gain is diffuse, not a structural idea

Total weight flipping between Kim and ours is 46,567, and 1,378 neurons
carry half of it. The 20 largest flippers are led by two giant hubs (degree
5,579 and 5,606, ~120k synapse weight each) that Kim places near 82% where
we place them near 86% — but summed over those 20 neurons the net is about
**−21 in our favour**. Kim's +361 is a long tail of small trades, which is
what more search time in one basin looks like, not a new idea about the
graph.

## Their file is not sifting-closed; ours is

Single-neuron sifting on Kim's ordering finds **5 improving moves worth +44**
(35,551,937 → 35,551,981, converged in 3 sweeps). The same program on ours
finds **zero**, as it did on Westfall's in November. Whatever Kim's search
is, exhaustive single-neuron sifting is not its last step. Those diagnostic
copies were deleted and never used. The policy at the top of this file
applies in full: posted files for analysis only, no seeding, nothing derived
from them submitted — the +44 included.

## Three neighbourhoods are now measured closed on our best

Asked what it would take to retake the lead, the honest first step was to
test what our own machinery can still see from 35,551,576:

| neighbourhood | result on our current best |
|---|---|
| single-neuron sifting (`mfas`) | **0** improving moves |
| contiguous block moves, sizes 2–512 (`solve2`) | **0** hits, 44 iterations / 79 kicks / 240 s |
| island ILS with kicks, hub moves, TopoShuffle, merge | **0** for six consecutive rounds (`runs/overnight11.log`) |

By contrast the same sifting finds +44 on Kim's file in three sweeps. Our
ordering is a deeper local optimum than theirs under the moves we own — and
theirs still scores 361 more. The weight Kim found is reachable from within
0.11% of our layout and **invisible to every neighbourhood we have
implemented.** That is the whole problem, stated precisely.

It also sets the shape of any estimate. Across the project's history, ten
successful new move types bought between 5,953 and 44,830 weight (median
15,462); nine documented attempts bought nothing. Nothing in that history
ever bought *hundreds*. So the expected outcome of another attempt is not
"a few hundred, just enough" — it is either zero or several thousand, and
the 362 needed to retake first is well inside the second case.

## What this costs us: "our basin is exhausted" was wrong

`DIVERSITY.md` concluded that our own basin was exhausted, on the evidence
that the control arm gained 7 weight in 30 minutes. Kim then took **+361**
out of a layout 0.11% from ours. At our measured rate of roughly 15 per core
per 4 minutes that is about a core-day — slow, but not exhausted. The
correct reading is that our search had **stalled**, not converged, and the
15 November conclusion that the headroom is in exploration rather than
polish is weakened: a day of someone else's polish in our own basin beat us.

**It does not touch the bound.** 35,551,937 leaves 902,792 weight — 2.15
points — below the certified ceiling of 36,454,729. The top four entries now
sit within 0.02% of the graph of one another while 2.15 points stay provably
unclaimed by any of them. That is the gap the papers are about, and this
week's race across the top of the board is a rounding error inside it.
