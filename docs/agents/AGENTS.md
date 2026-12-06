# Agent rules

Most rules here are enforced by code. Prose is only for the judgment calls at the bottom.

| Rule | Enforced by |
|---|---|
| One definition per helper: no two top-level functions with the same body (`slug`/`cost` were copied three times) | `tests/test_no_duplicate_helpers.py`; shared code goes in `media_recon/util.py` |
| Sealed held-out files are never edited; a new sealed set goes in a new dir and the old one moves to `diagnostic/` | `tests/test_guardrails.py::test_sealed_files_match_lock` (hashes in `guardrails.json`) |
| Every file in a sealed dir has a locked hash | `test_every_sealed_file_is_locked` |
| Only checkpoint modules read sealed data; tuning scores dev/validation | `test_only_checkpoint_modules_reference_sealed` |
| Loop runtime state (PID, logs, state.json) is not committed | `test_no_new_runtime_artifacts` |
| Imports sorted, no unused imports/variables, no unused loop vars (hand-fixed in #8, #9, #16 and 4fb9a2e) | `tests/test_lint.py` runs `ruff check .` with `[tool.ruff.lint]` in `pyproject.toml` |
| Tests pass on every push and PR | `.github/workflows/github-ci.yml` runs `python -m pytest -q` (install: `pip install -r requirements.txt pytest && pip install -e .`) |

Judgment calls (not enforced):
- Keep a change only if dev improves AND validation improves; dev-only gains are overfitting.
- Prefer structural fixes (new stage, new feature, new matcher) over thresholds or one-off vocabulary.
- Once you analyse misses on a held-out set it is a diagnostic set; build a new sealed one.
- Verify with `docs/agents/verify-skill.md` before opening a PR.
