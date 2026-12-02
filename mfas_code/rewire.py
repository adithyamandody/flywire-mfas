"""Degree-preserving random rewiring of a weighted directed graph. Pure stdlib.

usage: python3 -I rewire.py graph.csv out.csv [--seed S] [--swaps-per-edge K]
                            [--keep-reciprocity]
       python3 -I rewire.py --selftest

Null model: repeated double-edge swaps. Pick two connections a->b and c->d
uniformly at random and replace them with a->d and c->b. A swap is rejected if
it would create a self-loop (a==d or c==b) or a connection that already exists.
Each connection keeps its weight and its source, only the target moves, so

  * every node's in-degree and out-degree is exactly preserved,
  * the multiset of connection weights is exactly preserved,
  * every node's out-strength (summed outgoing weight) is exactly preserved
    (in-strength is NOT: weights travel with the source end).

Reciprocal pairs (a->b together with b->a) are NOT forbidden; they arise at the
rate the degree sequence dictates, which is the point of the null.

K swap ATTEMPTS per connection are made (default 10). After writing, the output
file is read back and the invariants above are asserted against the input.
"""
import csv, random, sys
from collections import Counter


def read_graph(path):
    with open(path, newline="") as f:
        r = csv.reader(f)
        header = next(r)
        src, dst, wt = [], [], []
        for a, b, w in r:
            src.append(int(a)); dst.append(int(b)); wt.append(int(w))
    return header, src, dst, wt


def rewire(src, dst, wt, seed=1, swaps_per_edge=10):
    """Return (new_dst, accepted, attempts). src and wt are unchanged."""
    m = len(src)
    ids = sorted(set(src) | set(dst))
    idx = {v: i for i, v in enumerate(ids)}
    n = len(ids)
    s = [idx[v] for v in src]
    d = [idx[v] for v in dst]
    present = set()
    for i in range(m):
        if s[i] == d[i]:
            raise ValueError("input has a self-loop")
        present.add(s[i] * n + d[i])
    if len(present) != m:
        raise ValueError("input has duplicate connections")
    rnd = random.Random(seed).random
    attempts = swaps_per_edge * m
    accepted = 0
    add = present.add; rem = present.remove
    for _ in range(attempts):
        i = int(rnd() * m); j = int(rnd() * m)
        a = s[i]; c = s[j]; b = d[i]; e = d[j]
        if a == e or c == b or b == e:
            continue
        k1 = a * n + e; k2 = c * n + b
        if k1 in present or k2 in present:
            continue
        rem(a * n + b); rem(c * n + e); add(k1); add(k2)
        d[i] = e; d[j] = b
        accepted += 1
    return [ids[v] for v in d], accepted, attempts


def rewire_keep_recip(src, dst, wt, seed=1, swaps_per_edge=10):
    """Degree-preserving rewiring that ALSO preserves reciprocity exactly.

    The ordinary null destroys reciprocity (NULLMODEL.md: 9.88% -> 2-3% of
    weight on reciprocated connections in the worm). Since reciprocal pairs
    are 2-cycles, they supply most of a real graph's certified floor, so
    "real vs null" may be measuring reciprocity rather than global loop
    structure. This null holds reciprocity fixed and randomises the rest, so
    the comparison isolates everything that is not a reciprocated pair.

    Two phases, each preserving in-degree, out-degree, out-strength and the
    weight multiset, because every connection keeps its source and its weight
    and only its destination moves.

    * Unreciprocated connections are swapped among themselves (a->b, c->e
      becomes a->e, c->b), rejecting any swap that would CREATE reciprocity.
    * Reciprocal pairs are re-paired among themselves: pairs {a,b} and {c,e}
      become {a,e} and {c,b}. The four connections involved keep their
      sources -- a->e, e->a, c->b, b->c -- so both results are reciprocated
      and every degree is untouched.

    Returns (new_dst, accepted, attempts) like rewire().
    """
    m = len(src)
    ids = sorted(set(src) | set(dst))
    idx = {v: i for i, v in enumerate(ids)}
    n = len(ids)
    s = [idx[v] for v in src]
    d = [idx[v] for v in dst]
    present = set()
    for i in range(m):
        if s[i] == d[i]:
            raise ValueError("input has a self-loop")
        present.add(s[i] * n + d[i])
    if len(present) != m:
        raise ValueError("input has duplicate connections")

    # where does the connection u->v live?
    at = {s[i] * n + d[i]: i for i in range(m)}
    uni = [i for i in range(m) if d[i] * n + s[i] not in present]
    # one entry per reciprocal pair, as (u, v) with u < v
    plist = [(s[i], d[i]) for i in range(m)
             if s[i] < d[i] and d[i] * n + s[i] in present]

    rnd = random.Random(seed).random
    accepted = 0
    attempts = swaps_per_edge * m

    # phase 1: unreciprocated among themselves, never creating reciprocity
    nu = len(uni)
    tries_u = (attempts * nu) // m if m else 0
    for _ in range(tries_u):
        i = uni[int(rnd() * nu)]; j = uni[int(rnd() * nu)]
        a = s[i]; b = d[i]; c = s[j]; e = d[j]
        if a == e or c == b or b == e or a == c:
            continue
        k1 = a * n + e; k2 = c * n + b
        if k1 in present or k2 in present:
            continue
        if e * n + a in present or b * n + c in present:
            continue                      # would create a reciprocal pair
        present.discard(a * n + b); present.discard(c * n + e)
        present.add(k1); present.add(k2)
        d[i] = e; d[j] = b
        accepted += 1

    # phase 2: re-pair reciprocal pairs, {a,b} + {c,e} -> {a,e} + {c,b}
    npr = len(plist)
    tries_r = attempts - tries_u
    for _ in range(tries_r):
        if npr < 2:
            break
        x = int(rnd() * npr); y = int(rnd() * npr)
        if x == y:
            continue
        a, b = plist[x]; c, e = plist[y]
        if len({a, b, c, e}) != 4:
            continue
        if any(t in present for t in
               (a * n + e, e * n + a, c * n + b, b * n + c)):
            continue
        i_ab = at[a * n + b]; i_ba = at[b * n + a]
        i_ce = at[c * n + e]; i_ec = at[e * n + c]
        for t in (a * n + b, b * n + a, c * n + e, e * n + c):
            present.discard(t); del at[t]
        d[i_ab] = e; d[i_ba] = c; d[i_ce] = b; d[i_ec] = a
        for i2 in (i_ab, i_ba, i_ce, i_ec):
            key = s[i2] * n + d[i2]
            present.add(key); at[key] = i2
        plist[x] = (min(a, e), max(a, e))
        plist[y] = (min(c, b), max(c, b))
        accepted += 1

    return [ids[v] for v in d], accepted, attempts


def check(src0, dst0, wt0, src1, dst1, wt1):
    """Assert the null keeps the invariants. Raises AssertionError otherwise."""
    assert len(src0) == len(src1), "connection count changed"
    assert Counter(src0) == Counter(src1), "out-degree sequence changed"
    assert Counter(dst0) == Counter(dst1), "in-degree sequence changed"
    assert sorted(wt0) == sorted(wt1), "weight multiset changed"
    os0 = Counter(); os1 = Counter()
    for a, w in zip(src0, wt0): os0[a] += w
    for a, w in zip(src1, wt1): os1[a] += w
    assert os0 == os1, "out-strength changed"
    assert all(a != b for a, b in zip(src1, dst1)), "self-loop created"
    assert len(set(zip(src1, dst1))) == len(src1), "duplicate connection created"


def stats(src, dst, wt):
    """(reciprocal pairs, weight on reciprocated connections)"""
    w = {(a, b): x for a, b, x in zip(src, dst, wt)}
    pairs = 0; rw = 0
    for (a, b), x in w.items():
        if (b, a) in w:
            rw += x
            if a < b: pairs += 1
    return pairs, rw


def selftest():
    rng = random.Random(12345)
    for trial in range(20):
        n = rng.randrange(8, 60)
        m = rng.randrange(n, min(n * (n - 1), 6 * n))
        es = set()
        while len(es) < m:
            a = rng.randrange(n); b = rng.randrange(n)
            if a != b: es.add((a * 1000003 + 7, b * 1000003 + 7))   # sparse ids
        es = sorted(es)
        src = [a for a, _ in es]; dst = [b for _, b in es]
        wt = [rng.randrange(2, 50) for _ in es]
        nd, acc, att = rewire(src, dst, wt, seed=trial, swaps_per_edge=10)
        check(src, dst, wt, src, nd, wt)
        assert att == 10 * m
        if trial == 0:
            assert nd != dst, "nothing moved"
            nd2, _, _ = rewire(src, dst, wt, seed=trial, swaps_per_edge=10)
            assert nd2 == nd, "not deterministic for a fixed seed"
    # the checker itself must catch a broken null
    src = [1, 2, 3]; dst = [2, 3, 1]; wt = [2, 3, 4]
    for bad in ([2, 3, 2], [1, 3, 2]):          # in-degree change; self-loop
        try:
            check(src, dst, wt, src, bad, wt)
        except AssertionError:
            pass
        else:
            raise SystemExit("selftest FAILED: checker accepted a bad null")
    try:
        check(src, dst, wt, src, dst, [2, 3, 5])
    except AssertionError:
        pass
    else:
        raise SystemExit("selftest FAILED: checker accepted changed weights")
    # a 3-ring admits no legal swap: must come back unchanged
    nd, acc, _ = rewire(src, dst, wt, seed=0)
    assert acc == 0 and nd == dst

    # the reciprocity-preserving mode: same invariants, plus reciprocity
    rng = random.Random(999)
    moved_somewhere = False
    for trial in range(20):
        n = rng.randrange(10, 60)
        m = rng.randrange(n, min(n * (n - 1), 6 * n))
        es = set()
        while len(es) < m:
            a = rng.randrange(n); b = rng.randrange(n)
            if a != b:
                es.add((a, b))
                if rng.random() < 0.45 and len(es) < m:
                    es.add((b, a))          # seed real reciprocity
        es = sorted(es)[:m]
        src = [a * 1000003 + 7 for a, _ in es]
        dst = [b * 1000003 + 7 for _, b in es]
        wt = [rng.randrange(2, 50) for _ in es]
        nd, acc, att = rewire_keep_recip(src, dst, wt, seed=trial)
        check(src, dst, wt, src, nd, wt)
        p0, r0 = stats(src, dst, wt)
        p1, r1 = stats(src, nd, wt)
        assert (p0, r0) == (p1, r1), (
            f"reciprocity changed: {p0} pairs/{r0} weight -> {p1}/{r1}")
        if nd != dst:
            moved_somewhere = True
        nd2, _, _ = rewire_keep_recip(src, dst, wt, seed=trial)
        assert nd2 == nd, "keep-reciprocity not deterministic for a fixed seed"
    assert moved_somewhere, "keep-reciprocity moved nothing in 20 graphs"
    print("selftest OK: 20 random graphs, degrees/weights/out-strength preserved, "
          "no self-loops or duplicates, checker rejects bad nulls; 20 more with "
          "--keep-reciprocity, pair count and reciprocated weight both exact")


def main(argv):
    if "--selftest" in argv:
        selftest(); return
    seed = 1; k = 10; keep = False; pos = []
    i = 1
    while i < len(argv):
        if argv[i] == "--seed": seed = int(argv[i + 1]); i += 2
        elif argv[i] == "--swaps-per-edge": k = int(argv[i + 1]); i += 2
        elif argv[i] == "--keep-reciprocity": keep = True; i += 1
        else: pos.append(argv[i]); i += 1
    if len(pos) != 2:
        sys.exit(__doc__)
    header, src, dst, wt = read_graph(pos[0])
    fn = rewire_keep_recip if keep else rewire
    nd, acc, att = fn(src, dst, wt, seed, k)
    with open(pos[1], "w", newline="") as f:
        f.write(",".join(header) + "\n")
        f.write("".join(f"{a},{b},{w}\n" for a, b, w in zip(src, nd, wt)))
    # verify from the file actually written, not from memory
    _, s1, d1, w1 = read_graph(pos[1])
    check(src, dst, wt, s1, d1, w1)
    moved = sum(1 for x, y in zip(dst, d1) if x != y)
    p0, r0 = stats(src, dst, wt); p1, r1 = stats(s1, d1, w1)
    tot = sum(wt)
    print(f"{pos[1]}: seed {seed}, {len(src):,} connections, {att:,} attempts, "
          f"{acc:,} accepted ({100*acc/att:.1f}%), {100*moved/len(src):.1f}% of targets differ")
    print(f"  verified: in/out degree sequences identical, weight multiset identical, "
          f"out-strength identical, no self-loops, no duplicates")
    print(f"  reciprocal pairs {p0:,} -> {p1:,}; weight on reciprocated connections "
          f"{100*r0/tot:.2f}% -> {100*r1/tot:.2f}%")
    if keep:
        assert (p0, r0) == (p1, r1), "keep-reciprocity did not preserve reciprocity"
        print("  verified: reciprocal-pair count and reciprocated weight unchanged")


if __name__ == "__main__":
    main(sys.argv)
