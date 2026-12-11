# ForgeMind

A neuro-symbolic AI that learns from scratch: no pre-defined symbols.
It generates its own symbols from ingested raw data, learning by reading
documents and chatting with users.

- **Neuro half:** Hermes (hermes3:8b via Ollama) — the sense organ. It
  perceives and proposes patterns; it does not name symbols.
- **Symbolic half:** a five-seat council, one seat per e-waste Linux
  node, that votes on whether a candidate earns a name.
- **Store:** a Ceph cluster across the same five nodes, holding the
  archive on CephFS.

## Status

Design closed 11 December 2026. Nothing built yet — the first build step
is Hermes (Ollama with hermes3:8b running), and the first-symbol
experiment waits on that.

## Layout

- `files/forgemind-design.pdf` — the consolidated design document.
- `files/first-five-seats.md` — the five council seats, the Ceph layout,
  and the agreed vote flow.
- `files/mood-pulses.md` — mood pulses: a signal every seat sees, never
  a vote.
- `files/first-symbols-codex.md` — parked cluster counts from the
  Abyssal Angels Painting codex, for the first-symbol experiment.
- `GOAL.md` — goal notes.
