# Why H01 human cortex does not give us a connectome

*First written 30 November 2026; corrected the same day after re-checking the
Avro schema — the conclusion held, the numbers behind it did not.*

We downloaded 162 of the 333 synapse shards (30 GB of ~63 GB) before
establishing that the dataset cannot answer the question we wanted to ask.
Recording it so nobody repeats the attempt.

## What we wanted

A human cortical data point for irreducible recurrence, to sit beside the
three invertebrate connectomes. H01 is a cubic millimetre of human temporal
cortex — about 57,000 cells, of which **16,087 are neurons**, and roughly 150
million synapses, openly released under CC-BY.

## Correction: we first read the wrong field

Each synapse record identifies both sides twice:

- `neuron_id` — the **c3-agglomerated object**, the one the paper's own
  analyses use;
- `base_neuron_id` — the **finer pre-agglomeration segment**.

Our first pass preferred `base_neuron_id`, believing it to be the
agglomeration. It is the opposite: the two differ for **76.6%** of records,
and the base ids are the more fragmented of the two. The original version of
this note reported 86.4 million distinct ids and 88.4% singletons; those
figures were computed from the wrong field. `mfas_code/h01_fetch.py` has been
fixed.

## What the data actually is, measured correctly

Re-reading shard 000 (962,656 synapses) on the correct `neuron_id` field:

| | `neuron_id` (correct) | `base_neuron_id` (what we first used) |
|---|---:|---:|
| distinct objects | 1,638,507 | 1,861,491 |
| objects with exactly 1 synapse | 94.2% | 97.6% |
| most synapses on any one object | 185 | 35 |

Using the right field improves the picture and does not change the verdict.
**1.64 million objects appear in a single shard of a volume containing 16,087
neurons.** A cortical pyramidal neuron carries thousands of synapses; here the
busiest object in the shard carries 185, and only 2,871 objects carry 20 or
more.

| objects with ≥ N synapses (shard 000) | count | share of synapse-ends |
|---|---:|---:|
| ≥ 2 | 95,136 | 19.8% |
| ≥ 10 | 6,646 | 7.4% |
| ≥ 20 | 2,871 | 4.8% |
| ≥ 100 | 4 | 0.0% |

## The failure is assembly, not detection

The synapse detection is good. Compartment labels on the two sides come out
as biology predicts:

| | share of synapses |
|---|---:|
| AXON → DENDRITE | 82.9% |
| AXON → SOMA | 0.3% |

82.9% axo-dendritic is right. What is missing is the step that links a neurite
to the soma it belongs to, and the literature gives the reason plainly: a
cubic millimetre truncates almost every process, many axons leave the volume
without ever reaching a soma, and only **104 of the 16,087 neurons** were
manually proofread, which the authors state is as far as one lab can go.

Ordering this graph would measure where the reconstruction broke neurites, not
how the brain is wired.

## What would be needed, and why it is not there

A mapping from object id to cell. The release (checked across all nine dated
directories in `gs://h01-release/data/`) has:

- `cell_bodies` — ~50k soma locations as meshes: positions, not a table
  linking segments to cells;
- `proofread_104` — 104 proofread neurons with meshes, skeletons and a
  `synapse_locations.csv`. Correct, and far too few to order;
- `c2` and `c3` — two agglomeration levels; the synapse export is already at
  c3, and c3 is what produced the counts above;
- `20250318/agg20201123c2_objinfo` — ~1.2 GB × N object-info export for the
  **c2** agglomeration. Not checked in detail; the most plausible remaining
  lead if anyone returns to this.

## What to do instead

MICrONS mouse visual cortex is the nearest mammalian cortex at neuron level:
~200,000 cells and ~523 million connections, served through CAVE as queryable
tables rather than a bulk download. It needs a free account, which is the one
step we cannot do unattended.

But it has the same disease in milder form: of those ~200,000 cells only
about **601 are extensively proofread**. Any MICrONS graph has to state
explicitly which subset it is built on, or it inherits exactly the artefact
this note exists to avoid.

That is the general shape of the problem. The four systems in
`RECURRENCE_PAPER.md` — *C. elegans*, the larva, and two fly volumes — are all
either complete nervous systems or exhaustively proofread brain regions. **No
mammalian connectome is yet either.** Until one is, a mammalian number carries
a caveat the invertebrate numbers do not.

Human cortex specifically stays out of reach until someone publishes a
cell-level connectivity table for H01, or images a volume large enough to
hold whole neurons.

## Disk

`data_h01/raw` has been deleted. The Avro reader (`mfas_code/avro_read.py`)
and the fetch pipeline are kept: they work, they are pure stdlib, and they
would be useful if a cell-level export appears.
