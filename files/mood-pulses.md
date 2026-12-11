# ForgeMind — mood pulses (sketch)

Sketched 10 Dec 2026, following the five-seat council sketch and the
agreed vote flow. Design sketch only — nothing built yet.

Status: accepted by Scott as written, 11 Dec 2026. Placement is now
agreed design: a signal every seat sees, never a vote.

## What a mood pulse is

A mood pulse is a small continuous signal, not a category and not a
symbol. It is carried by the neuro side and read by the symbolic side.

- It is produced when Hermes (hermes3:8b via the Ollama API) reads a
  document or a chat passage — the same reading that proposes a
  candidate symbol.
- It is a vector of numbers, not a label like "happy" or "dark". No
  mood names are pre-defined. If a recurring shape in the numbers
  ever earns a name, that naming goes through the council like any
  other symbol — it is not handed to the system in advance.
- It is attached to a reading, not to a machine. The Hermes laptop
  produces it; the council seats only ever see it.

This keeps the "learn from scratch" rule where it matters: the
vocabulary stays empty. Mood is perception, in the same sense as
the model's associations — the eyes, not the naming.

## Where it fits — answering the open question

From the seats sketch: do mood pulses sway council votes, or are
they a signal every seat sees but judges for itself?

Answer proposed here: **a signal every seat sees, never a vote.**

- The Counter fans the mood vector out with the candidate and its
  evidence passages, over the same plain-HTTP fan-out as the vote
  flow. Same candidate, same evidence, same mood for every seat.
- Mood never admits, rejects, or merges anything. Quorum stays
  3 of 5, on admit / reject / merge votes only.
- Each seat decides for itself what the signal means for its own
  question. That is the point of different lenses: the same pulse
  lands differently on the Poet than on the Skeptic.

## How each seat uses it

- **The Poet** — the main user. After a symbol is admitted, mood
  shapes the verse it carries: temperature, imagery lean, how
  stark or generous a verse reads. Mood is a verse input, not a
  voting input.
- **The Skeptic** — treats a strong pulse as a flag to check
  usefulness harder, not as a reason to admit. A candidate that
  only looks good because the reading felt intense gets more
  scrutiny, not less.
- **The Archivist** — records the mood at a symbol's birth, with
  the candidate, the votes, and the reasoning, on CephFS. Later
  readings of the same symbol get their own pulses. The change
  between them *is* drift: mood trajectory over time, which is
  what the drift visualisation would show.
- **The Counter** — ignores mood entirely. It votes on
  co-occurrence and frequency numbers alone. Keeping one seat
  blind to mood preserves an independent lens, which is what
  makes the council's verdict mean anything.
- **The Newcomer** — sees mood only as context for novelty: a
  candidate that feels new *and* arrives with a distinct pulse
  is more interesting than one that feels new on text alone.
  It still judges novelty, not mood.

## Storage

- Mood log lives on CephFS, next to the vote log and the admitted-
  symbol archive: one record per reading — candidate, timestamp,
  mood vector, source passage, and (once voted) the outcome.
- The Archivist writes it; the MDS on the Archivist's box serves it.
- No separate store, no new daemon. Mood is a field on records
  ForgeMind already keeps.

## First implementation — log only, in three phases

1. **Log only.** Hermes attaches a mood vector to each proposal;
   the Archivist stores it; nothing changes about any vote or
   any verse. This is the whole of phase 1, and it is enough to
   start collecting drift data.
2. **Poet only.** Once there are enough logged pulses to see
   patterns, the Poet may use mood when generating verse for
   admitted symbols. Votes still ignore it.
3. **Revisit, with data.** Only after phases 1–2, ask whether
   mood should influence anything else — and answer from the
   log, not from a guess. Default answer stays no.

## Open questions

- Dimensionality: decided 11 Dec 2026 — 3 numbers for phase 1,
  reassess from the log when moving into later phases. Do not fix
  a large vector up front.
- How Hermes derives it: decided 11 Dec 2026 — a small embedding
  taken from the model, reduced to 3 numbers. Needs plumbing to
  pull embeddings out of Ollama; either way the output is
  numbers, not words.
- Persistence: decided 11 Dec 2026 — mood carries across readings
  in one session, rather than resetting per reading. This changes
  the sketch's original assumption: consecutive pulses in a
  session now influence each other, so a pulse is not cleanly
  tied to one passage alone. Drift is still tracked per symbol
  across readings, but the Archivist's record needs the session
  link kept with each pulse.
- Rare-glyph link: a rare but heavy symbol arriving with a
  strong pulse is the shape of a mythic trigger. Watch for it
  in the log; do not build a trigger rule until one is seen.
