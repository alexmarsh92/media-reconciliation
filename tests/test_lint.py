"""Lint gate. Config lives in pyproject.toml [tool.ruff.lint] (single source of truth).

Rules: F (unused imports/variables, undefined names), I (sorted imports), B007 (unused loop variable).
Each was fixed by hand more than once before this gate existed (see docs/agents/AGENTS.md).
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_ruff_clean():
    proc = subprocess.run([sys.executable, "-m", "ruff", "check", "--no-cache", "."],
                          cwd=ROOT, capture_output=True, text=True)
    assert proc.returncode == 0, (
        f"{proc.stdout}{proc.stderr}\nFix with `python -m ruff check --fix .`. "
        "Rename an unused loop variable with a leading underscore. "
        "Do not add `# noqa`; remove the unused name instead.")
