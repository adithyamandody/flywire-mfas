"""Run our solver and our bound against the LOLIB benchmark, where the
true optimum is known.

usage: python3 -I lolib_bench.py raw_dir work_dir [secs_per_instance]

The linear ordering problem is the same objective as ours: order the nodes
so the weight above the diagonal is maximised. LOLIB's IO set ships proven
optima, so this measures two things our connectome work cannot:

  * how close our SEARCH gets to a known optimum, on instances nobody
    tuned it for;
  * how much slack our cycle-packing BOUND has when the answer is known.

The second is the one we have never been able to measure. On FlyWire the
bound is all we have; here we can see exactly how loose it is.

Pure stdlib; shells out to the existing springrank / ilsg / bound3c.
"""
import os
import re
import subprocess
import sys

raw, work = sys.argv[1], sys.argv[2]
secs = sys.argv[3] if len(sys.argv) > 3 else "5"
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
os.makedirs(work, exist_ok=True)


def read_mat(p):
    toks = open(p, encoding="utf-8", errors="replace").read().split("\n")
    # line 0 is a title; the first bare integer after it is n
    rest = " ".join(toks[1:]).split()
    n = int(rest[0])
    vals = [int(float(x)) for x in rest[1:1 + n * n]]
    if len(vals) != n * n:
        raise ValueError(f"{p}: expected {n*n} entries, got {len(vals)}")
    return n, vals


def read_opt(p):
    """Two formats ship in this library: a 'Value : N' block, and a header
    line reading '... optimum solution (value N)'."""
    t = open(p, encoding="utf-8", errors="replace").read()
    m = re.search(r"Value\s*:\s*(\d+)", t)
    if m:
        return int(m.group(1))
    m = re.search(r"value\s+(\d+)\s*\)", t, re.I)
    return int(m.group(1)) if m else None


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT).stdout


names = sorted(f[:-4] for f in os.listdir(raw) if f.endswith(".mat"))
print(f"{len(names)} instances\n")
print(f"{'instance':<12s}{'n':>4s}{'optimum':>11s}{'ours':>11s}{'gap%':>8s}"
      f"{'bound':>11s}{'slack%':>8s}")

tot_gap = tot_slack = solved = 0
rows = []
for name in names:
    n, vals = read_mat(os.path.join(raw, name + ".mat"))
    opt = read_opt(os.path.join(raw, name + ".opt"))
    neg = sum(v for v in vals if v < 0)
    if neg:
        # Our pipeline assumes non-negative weights: sifting gains and the
        # cycle-packing bound both rely on it. Silently dropping negative
        # entries inflates the total and makes the comparison meaningless --
        # it briefly looked like we had beaten three published optima.
        print(f"{name:<12s}{n:>4d}  skipped: {sum(1 for v in vals if v < 0)} "
              f"negative entries (sum {neg})")
        continue
    g = os.path.join(work, name + ".csv")
    with open(g, "w") as f:
        f.write("Source Node  ID,Target Node ID,Edge Weight\n")
        for i in range(n):
            for j in range(n):
                if i != j and vals[i * n + j] > 0:
                    f.write(f"{i},{j},{vals[i*n+j]}\n")
    init = os.path.join(work, name + ".init.csv")
    out = os.path.join(work, name + ".out.csv")
    run(["./mfas_code/springrank", g, init, "0.01", "3000"])
    run(["./mfas_code/ilsg", g, out, secs, "1", init,
         "0", "8", "1", "0", "0", "0", "0", "2", "64", "0.04", "1",
         "0.3", "0", "-1", "1", "0.3", "32", "1", "0.3",
         "0", "12", "1", "0.3", "0", "2000", "1", "0", "0"])
    sc = run(["python3", "-I", "mfas_code/score.py", g, out])
    m = re.search(r"FORWARD weight \.+ ([\d,]+)", sc)
    ours = int(m.group(1).replace(",", "")) if m else 0
    bo = run(["./mfas_code/bound3c", g, "5", "6"])
    mb = re.search(r"UPPER BOUND on forward weight\s+(\d+)", bo)
    bound = int(mb.group(1)) if mb else None
    if opt is None:
        print(f'{name:<12s}{n:>4d}  (no optimum in file, skipped)')
        continue
    gap = 100.0 * (opt - ours) / opt
    slack = 100.0 * (bound - opt) / opt if (bound and opt) else None
    if ours >= opt:
        solved += 1
    tot_gap += gap
    if slack is not None:
        tot_slack += slack
    rows.append((name, n, opt, ours, gap, bound, slack))
    print(f"{name:<12s}{n:>4d}{opt:>11,}{ours:>11,}{gap:>7.3f}%"
          f"{(bound or 0):>11,}{(slack if slack is not None else 0):>7.2f}%")

k = len(rows)
print(f"\n  instances                        {k}")
print(f"  reached the proven optimum       {solved} of {k}")
print(f"  mean gap below optimum           {tot_gap/k:.4f}%")
print(f"  mean bound slack above optimum   {tot_slack/k:.2f}%")
