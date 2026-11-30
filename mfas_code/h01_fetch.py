"""Download and reduce the H01 human cortex synapse export.

usage: python3 -I h01_fetch.py raw_dir out_dir [workers] [first] [last]

The export is 333 Avro shards, about 159 GB, holding roughly 150 million
synapses. Each worker takes a shard, downloads it, reduces it to
(pre_neuron, post_neuron) -> synapse count, and writes that to a small
per-shard CSV. The raw shard is kept, since the caller asked for the data
itself; `--drop` deletes each shard after reducing it if disk is tight.

Resumable: a shard whose output CSV already exists is skipped, so the job
can be stopped and restarted.

Pure stdlib. Avro decoding is in avro_read.py.
"""
import os
import sys
import time
import urllib.request
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from avro_read import records                                   # noqa: E402

BASE = ("https://storage.googleapis.com/h01-release/data/20210729/"
        "c3/synapses/exported/export%012d")
raw_dir, out_dir = sys.argv[1], sys.argv[2]
workers = int(sys.argv[3]) if len(sys.argv) > 3 else 6
first = int(sys.argv[4]) if len(sys.argv) > 4 else 0
last = int(sys.argv[5]) if len(sys.argv) > 5 else 332
DROP = "--drop" in sys.argv
os.makedirs(raw_dir, exist_ok=True)
os.makedirs(out_dir, exist_ok=True)
t0 = time.time()
done = 0


def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def one(args):
    idx, raw_dir, out_dir, DROP = args
    out = os.path.join(out_dir, f"edges{idx:03d}.csv")
    if os.path.exists(out) and os.path.getsize(out) > 0:
        return 0, 0
    shard = os.path.join(raw_dir, f"shard{idx:03d}.avro")
    if not (os.path.exists(shard) and os.path.getsize(shard) > 1_000_000):
        tmp = shard + ".part"
        req = urllib.request.Request(BASE % idx,
                                     headers={"User-Agent": "research/1.0"})
        with urllib.request.urlopen(req, timeout=900) as r, open(tmp, "wb") as f:
            while True:
                chunk = r.read(1 << 22)
                if not chunk:
                    break
                f.write(chunk)
        os.replace(tmp, shard)
    pair = {}
    n = 0
    for rec in records(shard):
        pre = rec.get("pre_synaptic_site") or {}
        post = rec.get("post_synaptic_partner") or {}
        # `neuron_id` is the c3-AGGLOMERATED object; `base_neuron_id` is the
        # finer pre-agglomeration segment. An earlier version of this file had
        # that backwards and preferred the base id, which is the fragment.
        # Checked against the schema and one shard: the two differ for 76.6%
        # of records, and neuron_id yields 1.64M objects against
        # base_neuron_id's 1.86M. Neither is a cell -- see H01_NOTE.md -- but
        # neuron_id is the correct field, so it is the one used.
        a = pre.get("neuron_id")
        b = post.get("neuron_id")
        a = int(a) if a is not None else None
        b = int(b) if b is not None else None
        if a is None or b is None:
            continue
        c = rec.get("confidence")
        k = (a, b, 1 if (c is not None and c >= 0.5) else 0)
        pair[k] = pair.get(k, 0) + 1
        n += 1
    tmp = out + ".part"
    with open(tmp, "w") as f:
        f.write("pre,post,conf_ge_0_5,synapses\n")
        for (a, b, hi), c in pair.items():
            f.write(f"{a},{b},{hi},{c}\n")
    os.replace(tmp, out)
    if DROP:
        os.remove(shard)
    log(f"shard {idx:3d}: {n:,} synapses, {len(pair):,} pairs")
    return n, len(pair)


def main():
    idxs = [(i, raw_dir, out_dir, DROP) for i in range(first, last + 1)]
    todo = [a for a in idxs
            if not os.path.exists(os.path.join(out_dir, f"edges{a[0]:03d}.csv"))]
    log(f"{len(todo)} shards left of {len(idxs)}, {workers} processes")
    tot = pairs = done = 0
    # processes, not threads: decoding is CPU-bound, so threads are serialised
    # by the GIL and were measurably slower than a single thread.
    with ProcessPoolExecutor(max_workers=workers) as ex:
        for n, p in ex.map(one, todo):
            tot += n
            pairs += p
            done += 1
            el = (time.time() - t0) / 60
            if done % 5 == 0:
                log(f"-- {done}/{len(todo)} in {el:.1f} min "
                    f"({done/max(el,.01):.2f} shards/min)")
    log(f"DONE: {tot:,} synapses, {pairs:,} pair-records, "
        f"{(time.time()-t0)/60:.1f} min")


if __name__ == "__main__":
    main()
