# Why H01 human cortex does not give us a connectome (30 November 2026)

We downloaded 162 of the 333 synapse shards (30 GB of ~63 GB) before
establishing that the dataset cannot answer the question we wanted to ask.
Recording it so nobody repeats the attempt.

## What we wanted

A human cortical data point for irreducible recurrence, to sit beside the
mouse (MICrONS) and the three invertebrate connectomes. H01 is a cubic
millimetre of human temporal cortex, about 57,000 cells and 150 million
synapses, openly released.

## What the data actually is

The synapse export identifies each side of a synapse by a **segmentation
ID**, not a cell. Across 60 shards:

| synapses attached to an ID | distinct IDs | share |
|---|---|---|
| exactly 1 | 76,370,457 | **88.4%** |
| 2–3 | 7,497,871 | 8.7% |
| 4–7 | 1,647,029 | 1.9% |
| ≥100 | 8,224 | **0.01%** |

**86.4 million distinct IDs in a volume containing about 50,000 cells.**
Nearly nine in ten carry a single synapse. These are fragments produced by
automated segmentation, not neurons.

Ordering that graph would measure the segmentation algorithm, not the brain.
Irreducible recurrence computed on it would be a statement about where the
reconstruction broke neurites, which is exactly the kind of artefact the
rest of this work has been careful to exclude.

## What would be needed, and why it is not there

A mapping from segment ID to cell. The release has:

- `cell_bodies`: locations of ~50k somas, as meshes — positions, not a
  segment-to-cell table;
- `proofread_104`: 104 manually proofread neurons, too few to measure;
- `c2` and `c3`: two agglomeration levels, but the synapse export is already
  at c3 and that is what produced the 86M fragments.

We also checked `base_neuron_id`, which the records carry alongside
`neuron_id`. It is **not** an agglomeration to cells: a single shard holds
387,113 distinct base IDs against 358,595 segment IDs — more, not fewer.
That hypothesis was wrong and the correction cost one restart.

## What to do instead

MICrONS mouse visual cortex. Its CAVE infrastructure publishes proofread,
cell-typed tables and is queryable rather than requiring a bulk download, so
the cell-versus-fragment problem is already solved upstream. It needs a free
account, which is the one step we cannot do unattended.

Human cortex stays out of reach until someone publishes a cell-level
connectivity table for H01.

## Disk

`data_h01/raw` holds ~30 GB of shards and can be deleted. The Avro reader
(`mfas_code/avro_read.py`) and the fetch pipeline are kept: they work, they
are pure stdlib, and they would be useful if a cell-level export appears.
