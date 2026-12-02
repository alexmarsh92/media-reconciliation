# ADR 0001 — Restart #4 objective redesign (autoresearch loop)

## Context

Restart #4 of the jump plan redesigned the objective of the overnight
autoresearch loop (`tools/autoresearch/loop.py`). Before this redesign the
loop selected on the DEV composite only and used the held-out adversarial
set as its checkpoint.

## Decision

- **SELECT** = mean(DEV composite, VALIDATION composite)
- **GATE** = old adversarial set (`data/adversarial`), demoted to a
  diagnostic: must not drop
- **CHECK** = SEALED held-out v2 (`data/sealed_holdout`) scored at
  checkpoints only, never selects

## Rationale

- Averaging DEV and VALIDATION composites for selection keeps the loop
  from overfitting one generator.
- The adversarial set no longer picks winners or serves as the
  checkpoint; as a diagnostic gate it only has to not drop.
- The sealed held-out set is scored at checkpoints only, so it never
  selects.

Source: decision record formerly held in a comment block at the top of
`tools/autoresearch/loop.py`; moved here by the Comment Sicko audit
(2026-12-01).
