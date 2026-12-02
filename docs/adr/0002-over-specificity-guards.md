# ADR 0002 — Over-specificity guards (autoresearch loop)

## Context

Restart #3, after the exp-47 overfit: the autoresearch loop
(`tools/autoresearch/loop.py`) was keeping vendor-specific tuning that
overfit the DEV generator. These guards constrain how specific a kept
change may be.

## Decision

- At most `MAX_VENDOR_ALIAS_ADDS` vendor-specific alias entries may be
  added beyond the baseline table.
- Single-string changes (alias +/-) must clear a larger DEV gain to be
  kept (`SPECIFIC_MIN_GAIN`).
- Vendor-alias proposals are sampled far less often than generic
  abbreviation expansions.

## Rationale

The guards make over-specific changes harder to propose and harder to
keep than generic ones, so a kept change has to earn its specificity
with a larger gain. The alias-add cap is backed by the resolver, which
replaces per-vendor aliases (`MAX_VENDOR_ALIAS_ADDS`, env
`AUTORESEARCH_MAX_ALIAS_ADDS`).

Source: decision record formerly held in a comment block in
`tools/autoresearch/loop.py`; moved here by the Comment Sicko audit
(2026-12-01).
