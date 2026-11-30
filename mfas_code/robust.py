"""How much of a cycle-packing bound survives if the connectome is wrong?

usage: python3 -I robust.py graph.csv cycles.txt [--trials N] [--seed S]

A packing proves that every ordering of the connectome must point at least
`packed` weight backward. That proof assumes the graph is correct. It is not:
reconstructions disagree with each other, weak connections replicate poorly
between hemispheres, and a false merge invents connections that were never
there.

The saving property is that **any subset of a valid packing is still a valid
packing**. Drop some connections from the graph, drop every cycle that used
one, and what is left is a genuine certificate for the damaged graph. So the
robustness of the bound can be computed exactly from the certificate alone --
no re-solving, no re-packing, and the answer is itself proved rather than
estimated.

Three error models, all applied as connection DELETION. Deletion is the
conservative direction: a connection that exists but is missing from the data
can only add cycles, so it can only raise the floor. Spurious connections are
what hurt, and removing them is how we test for them.

  adversarial   an attacker picks which connections are wrong, taking them
                in order of how much packed weight each one carries. This is
                a strong attacker but not the strongest: it ranks once up
                front rather than re-ranking after each deletion, and the
                optimal choice is a max-coverage problem that is NP-hard. So
                the true worst case is somewhat worse than reported. Note
                this is a pessimistic model in another sense too -- it
                assumes errors land exactly where they hurt most, which no
                real reconstruction does.

  uniform       each connection is wrong independently with probability p.
                Computed in closed form: a cycle of length k survives with
                probability (1-p)^k, so the expected surviving bound is
                sum over cycles of push * (1-p)^len. Simulated too, to check
                the algebra.

  weak-first    every connection carrying fewer than k synapses is deleted.
                This is the realistic one. FlyWire itself requires 5 synapses
                before it calls a connection, and a single-synapse connection
                in hemibrain has roughly a 2-in-5 chance of reappearing in one
                FlyWire hemisphere. If a result rests on connections the field
                already distrusts, this is where it shows.

Deleting connections also shrinks the total weight, so the surviving floor is
reported as a percentage of the *damaged* graph's total, which is the honest
comparison.

Pure stdlib.
"""
import csv
import random
import sys


def key(a, b):
    return (a << 64) | b


def load(graph_path, cyc_path):
    w = {}
    total = 0
    with open(graph_path, newline="") as f:
        r = csv.reader(f)
        next(r)
        for s, t, x in r:
            x = int(x)
            total += x
            w[key(int(s), int(t))] = w.get(key(int(s), int(t)), 0) + x

    cycles = []           # (push, (edge keys...))
    skipped = 0
    with open(cyc_path) as f:
        for line in f:
            p = line.split()
            if len(p) < 3:
                skipped += 1
                continue
            try:
                push = int(p[0])
                nodes = [int(x) for x in p[1:]]
            except ValueError:
                skipped += 1
                continue
            if push <= 0 or len(set(nodes)) != len(nodes):
                skipped += 1
                continue
            ks = tuple(key(nodes[i], nodes[(i + 1) % len(nodes)])
                       for i in range(len(nodes)))
            if any(k not in w for k in ks):
                skipped += 1
                continue
            cycles.append((push, ks))
    return w, total, cycles, skipped


def floor_pct(packed, total):
    return 100.0 * packed / total if total else 0.0


def report(label, packed, total, base_packed, base_total, ndel, delw):
    print(f"  {label:<22s} {ndel:>9,} {delw:>12,} {packed:>12,} "
          f"{floor_pct(packed, total):>9.3f}%  "
          f"{floor_pct(packed, total) - floor_pct(base_packed, base_total):>+7.3f}")


def main():
    graph_path, cyc_path = sys.argv[1], sys.argv[2]
    trials = int(sys.argv[sys.argv.index("--trials") + 1]) if "--trials" in sys.argv else 3
    seed = int(sys.argv[sys.argv.index("--seed") + 1]) if "--seed" in sys.argv else 1

    w, total, cycles, skipped = load(graph_path, cyc_path)
    packed = sum(p for p, _ in cycles)
    print(f"graph   {len(w):,} connections, total weight {total:,}")
    print(f"packing {len(cycles):,} cycles, forces {packed:,} backward "
          f"({floor_pct(packed, total):.3f}%)   lines skipped: {skipped}")

    # which cycles use each connection
    bycyc = {}
    for i, (p, ks) in enumerate(cycles):
        for k in ks:
            bycyc.setdefault(k, []).append(i)
    print(f"connections carrying packed weight: {len(bycyc):,} "
          f"({100*len(bycyc)/len(w):.1f}% of all)")

    hdr = (f"\n  {'model':<22s} {'deleted':>9s} {'del weight':>12s} "
           f"{'floor wt':>12s} {'floor':>10s} {'change':>8s}")

    # ---- weak-first: delete every connection below k synapses -------------
    print(hdr)
    print("  " + "-" * 78)
    report("baseline", packed, total, packed, total, 0, 0)
    for k in (2, 3, 4, 5, 6, 11):
        dead = {e for e, x in w.items() if x < k}
        if not dead:
            continue
        delw = sum(w[e] for e in dead)
        alive = sum(p for p, ks in cycles if not any(x in dead for x in ks))
        report(f"weak-first <{k} syn", alive, total - delw, packed, total,
               len(dead), delw)

    # ---- uniform random ---------------------------------------------------
    print()
    for p_err in (0.001, 0.01, 0.02, 0.05, 0.10):
        # closed form: cycle of length L survives with prob (1-p)^L
        exp_alive = sum(p * (1 - p_err) ** len(ks) for p, ks in cycles)
        exp_total = total * (1 - p_err)
        report(f"uniform p={p_err:<6.3f}(calc)", int(exp_alive), exp_total,
               packed, total, int(len(w) * p_err), int(total * p_err))

    rng = random.Random(seed)
    for p_err in (0.01, 0.05):
        got = []
        for _ in range(trials):
            dead = {e for e in w if rng.random() < p_err}
            delw = sum(w[e] for e in dead)
            alive = sum(p for p, ks in cycles if not any(x in dead for x in ks))
            got.append((alive, total - delw, len(dead), delw))
        a = sum(g[0] for g in got) / len(got)
        t = sum(g[1] for g in got) / len(got)
        report(f"uniform p={p_err:<6.3f}(sim)", int(a), t, packed, total,
               int(sum(g[2] for g in got) / len(got)),
               int(sum(g[3] for g in got) / len(got)))

    # ---- adversarial: greedily delete the most damaging connection --------
    print()
    live = [True] * len(cycles)
    lost = {k: sum(cycles[i][0] for i in v) for k, v in bycyc.items()}
    order = sorted(lost, key=lambda k: -lost[k])
    alive = packed
    delw = 0
    dead = set()
    targets = [1, 10, 100, 1000, 10000, 100000]
    ti = 0
    for n, k in enumerate(order, 1):
        if k in dead:
            continue
        dead.add(k)
        delw += w[k]
        for i in bycyc[k]:
            if live[i]:
                live[i] = False
                alive -= cycles[i][0]
        while ti < len(targets) and len(dead) >= targets[ti]:
            report(f"adversarial {targets[ti]:,} del", alive, total - delw,
                   packed, total, len(dead), delw)
            ti += 1
        if ti >= len(targets):
            break


if __name__ == "__main__":
    main()
