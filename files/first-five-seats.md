# ForgeMind — first five council seats (sketch)

Sketched 10 Dec 2026. Design sketch only — nothing built yet.

## The shape

Five e-waste Linux boxes. Each box is two things at once:

- a **council seat** — it votes on whether a candidate symbol earns a name;
- a **Ceph storage node** — it contributes drives to a shared, replicated store.

The Hermes laptop is the sense organ only. It proposes candidate symbols
(hermes3:8b via the Ollama API) and does not vote. The council disposes.

A vote: Hermes sends a candidate plus its evidence passages to the five
seats. Each seat votes **admit / reject / merge**. The Counter tallies.
**3 of 5 decides.** The Archivist writes the outcome to the archive.
Votes are asynchronous — the council tallies at quorum and does not wait
for stragglers.

Shared frame, different lenses: every seat votes on the same candidate
with the same evidence. What differs is how each seat sees it.

## How a vote works (agreed 10 Dec 2026)

1. **Hermes proposes.** It sends the candidate and its evidence passages
   to the Counter.
2. **The Counter fans it out.** It posts the candidate to the other four
   seats over plain HTTP on the LAN, and votes itself from the numbers.
   When the numbers point at an existing symbol the candidate overlaps,
   it attaches that as the suggested merge target (decided 11 Dec 2026).
3. **The seats vote.** Each one answers admit, reject, or merge, with a
   sentence of reasoning.
4. **The Counter tallies at 3 votes.** Quorum is 3 of 5 — it does not wait
   for stragglers.
5. **The Archivist records it.** The outcome, all the votes, and the
   reasoning go into the archive on CephFS.

If a seat is down, its vote is just missing and the council proceeds at
quorum. If fewer than three seats are up, the candidate waits in a queue
until quorum is reachable — Hermes holds it, it does not get dropped.
A late vote after the tally still gets written to the log; it just does
not change the outcome.

Network: 1 GbE for now. Vote traffic is a few kilobytes of text. Ceph
recovery is the only thing that wants more bandwidth, and a second NIC
per box is a later upgrade, not a day-one need.

## The five seats

### Seat 1 — The Poet
- **Asks:** can this symbol carry verse?
- **Model:** llama3.1:8b — decided 11 Dec 2026; creative model, warm temperature (~0.9)
- **Knows:** the painting codex
- **Hardware:** heaviest compute of the council; if any box has a GPU, it goes here
- **Storage:** light — 1 drive / 1 OSD

### Seat 2 — The Skeptic
- **Asks:** is it actually useful?
- **Model:** mistral:7b — decided 11 Dec 2026; strict model, cold temperature (~0.2)
- **Knows:** the chat logs, how ForgeMind is really used
- **Hardware:** moderate
- **Storage:** light — 1 drive / 1 OSD

### Seat 3 — The Archivist
- **Asks:** does it fit the symbols we already have?
- **Model:** llama3.2:3b — decided 11 Dec 2026; small, cool temperature (~0.4)
- **Knows:** the admitted-symbol archive
- **Also:** record-keeper — writes admitted symbols to the archive on CephFS;
  hosts the active CephFS metadata server (MDS)
- **Hardware:** moderate; needs good access to the Ceph store
- **Storage:** medium — 2 drives / 2 OSDs

### Seat 4 — The Counter
- **Asks:** what do the numbers say?
- **Model:** none. Pure statistics — co-occurrence counts, frequency, surprise.
  The statistics-only approach lives here, as a council seat.
- **Knows:** the counts, nothing else
- **Also:** tally-keeper — counts the council's votes
- **Hardware:** weakest box is fine for compute (no model to run), which is
  exactly why it carries the storage weight
- **Storage:** heavy — 3–4 drives / 3–4 OSDs

### Seat 5 — The Newcomer
- **Asks:** is it genuinely new?
- **Model:** gemma2:2b — decided 11 Dec 2026; small, warm temperature (~0.7)
- **Knows:** nothing — no memory of past symbols, fresh eyes only
- **Hardware:** light
- **Storage:** medium — 2 drives / 2 OSDs

Models decided 11 Dec 2026: Poet llama3.1:8b, Skeptic mistral:7b,
Archivist llama3.2:3b, Newcomer gemma2:2b, Counter none. Favour small
models on CPU-only boxes; a larger model on the Poet is a later
upgrade to revisit, not a day-one choice.

## The Ceph side

- **5 nodes, 5 monitors.** Monitors vote by majority, same odd-number
  logic as the council — quorum tolerates 2 monitors down.
- **Replication 3x.** Any one node can die and nothing is lost; two down
  and the data survives but the cluster is degraded until a node returns.
- **CephFS** for the shared archive: admitted symbols with birth passages,
  drift records, the codex corpus, poetic memory, the verse archive, and
  the council vote log. The archive is the thing that must not die, so it
  lives replicated across the cluster, not on one box.
- **Managers:** active + standby. **MDS:** active on the Archivist,
  standby on another node.
- **Drives to start:** 1 + 1 + 2 + 4 + 2 = 10 OSDs. Add a drive to any
  machine any time and Ceph rebalances onto it. Storage weight follows
  compute lightness: the Counter carries the most because it runs no model.

## Honest constraints (from Ceph's own docs)

- **RAM is the binding constraint.** Each OSD targets ~4 GB of RAM, and
  Ceph advises budgeting ~8 GB per OSD including margin and recovery
  spikes. An e-waste box with 8–16 GB cannot run a big model *and* many
  OSDs — which is why the model nodes carry few drives and the Counter
  carries the most.
- **Ceph's docs recommend separating Ceph daemons from other heavy
  processes.** The dual-purpose setup goes against that advice on
  purpose. The mitigation is the split above: heavy compute and heavy
  storage live on different seats, not the same box.
- **Network:** 1 GbE works for a home cluster this size, but a node
  failure or a rebalance will saturate it for hours, and vote traffic
  shares the same link. A second NIC per box for Ceph's replication
  traffic, or 10 GbE later, is the upgrade path — not a day-one need.
- **Drives:** check e-waste drives are not SMR (shingled) — SMR drives
  slow to a crawl during Ceph repairs. CMR / NAS / enterprise drives.
  Old drives *will* fail; that is what Ceph is for, but expect slow
  recovery on spinning disks over 1 GbE.
- **Votes are slow on CPU-only boxes.** An 8B model on an old CPU
  answers in tens of seconds, not milliseconds. That is why votes are
  async and quorum-based, not blocking.

## Open questions

- Exact models per seat — **decided 11 Dec 2026**: Poet llama3.1:8b,
  Skeptic mistral:7b, Archivist llama3.2:3b, Newcomer gemma2:2b,
  Counter none.
- Where mood pulses fit — **decided 11 Dec 2026**: a signal every
  seat sees, never a vote. See `mood-pulses.md` — 3 numbers, small
  embedding, carried across a session, log-only first.
- What a merge vote merges *into* — **decided 11 Dec 2026**: the
  Counter proposes the merge target, from the numbers — which
  admitted symbol the candidate overlaps most — attached when it
  fans the candidate out.
- How admitted symbols become verse — **decided 11 Dec 2026**:
  verse at birth. Every admitted symbol gets a verse when admitted,
  built from its birth passages and its birth mood.
- How drift is tracked and shown — **decided 11 Dec 2026**: a map
  plus a biggest-movers list. The map plots all symbols in mood
  space, each with a trail from its birth point to where it is now.
  The list ranks symbols by how far they have drifted from birth,
  biggest first, to flag symbols worth revisiting.
