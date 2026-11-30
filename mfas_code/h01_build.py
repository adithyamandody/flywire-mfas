"""Merge the per-shard H01 edge lists into one connectome graph.

usage: python3 -I h01_build.py edges_dir out_prefix [minw] [--hiconf]

The shards are not partitioned by neuron, so the same pair of segments can
appear in many of them: within one shard almost every synapse had a distinct
pair, which means the real aggregation has to be global.

That is why this does not build a dictionary. There are on the order of
320 million synapse records, and a Python dict keyed by pair would need tens
of gigabytes. Instead the per-shard files are streamed through the system
`sort`, which spills to disk, and equal keys are then counted in one pass.

`--hiconf` keeps only synapses the detector scored at or above 0.5
confidence, the threshold a published derivative of this dataset used.
`minw` drops connections below that many synapses, as for the other
connectomes here.

Writes:
  <out_prefix>_graph.csv   the challenge-format graph
  <out_prefix>_stats.txt   what was kept and what was dropped
"""
import os
import subprocess
import sys

edges_dir, out_prefix = sys.argv[1], sys.argv[2]
minw = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 2
hiconf = "--hiconf" in sys.argv

files = sorted(f for f in os.listdir(edges_dir) if f.startswith("edges"))
if not files:
    sys.exit("no edge files found in " + edges_dir)
print(f"merging {len(files)} shard files, minw={minw}, hiconf={hiconf}")

tmp = out_prefix + "_sorted.tmp"
cat = out_prefix + "_cat.tmp"

with open(cat, "w") as out:
    for i, fn in enumerate(files):
        with open(os.path.join(edges_dir, fn)) as f:
            next(f, None)                                   # header
            for line in f:
                pre, post, hi, n = line.rstrip("\n").split(",")
                if hiconf and hi != "1":
                    continue
                if pre == post:                             # self-contact
                    continue
                out.write(f"{pre} {post} {n}\n")
        if (i + 1) % 50 == 0:
            print(f"  staged {i+1}/{len(files)}", flush=True)

print("sorting on disk (this is the heavy step)...", flush=True)
env = dict(os.environ, LC_ALL="C")
subprocess.run(["sort", "-k1,1", "-k2,2", "-S", "2G", "-o", tmp, cat],
               check=True, env=env)
os.remove(cat)

pairs = kept = dropped_pairs = 0
syn_total = syn_kept = 0
nodes = {}
rows = []
cur = None
run = 0
with open(tmp) as f:
    for line in f:
        a, b, n = line.split()
        n = int(n)
        syn_total += n
        if (a, b) != cur:
            if cur is not None:
                pairs += 1
                if run >= minw:
                    kept += 1
                    syn_kept += run
                    for x in cur:
                        if x not in nodes:
                            nodes[x] = len(nodes)
                    rows.append((nodes[cur[0]], nodes[cur[1]], run))
                else:
                    dropped_pairs += 1
            cur, run = (a, b), 0
        run += n
    if cur is not None:
        pairs += 1
        if run >= minw:
            kept += 1
            syn_kept += run
            for x in cur:
                if x not in nodes:
                    nodes[x] = len(nodes)
            rows.append((nodes[cur[0]], nodes[cur[1]], run))
        else:
            dropped_pairs += 1
os.remove(tmp)

g = out_prefix + "_graph.csv"
with open(g, "w") as f:
    f.write("Source Node  ID,Target Node ID,Edge Weight\n")
    for a, b, w in rows:
        f.write(f"{a},{b},{w}\n")

stats = (
    f"H01 human cortex, built {len(files)} shards\n"
    f"  hi-confidence filter      {hiconf}\n"
    f"  synapse records read      {syn_total:,}\n"
    f"  distinct segment pairs    {pairs:,}\n"
    f"  pairs kept (>= {minw} syn)    {kept:,}\n"
    f"  pairs dropped             {dropped_pairs:,}\n"
    f"  segments with an edge     {len(nodes):,}\n"
    f"  weight in kept graph      {syn_kept:,}\n")
open(out_prefix + "_stats.txt", "w").write(stats)
print("\n" + stats)
print(f"wrote {g}")
