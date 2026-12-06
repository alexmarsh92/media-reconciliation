"""Documented CI in docs/agents/AGENTS.md must match the real workflow.

The CI row went stale at c46db63 (2026-11-28): the workflow was moved to
.github/workflows/github-ci.yml and enabled, but AGENTS.md still cited
ci/github-ci.yml as inactive. This test fails on that wording.
"""
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGENTS = ROOT / "docs/agents/AGENTS.md"
WORKFLOWS = ROOT / ".github" / "workflows"
STALE_SHA = "c46db63f343d02bc54422ea88b134197c544b906"
STALE_FIXTURE = ROOT / "tests/fixtures/agents-stale-ci-c46db63.md"


def _tests_pass_row(text):
    for line in text.splitlines():
        if line.startswith("|") and "Tests pass on every push and PR" in line:
            return line
    return None


def ci_doc_errors(agents_text, root=ROOT):
    errors = []
    row = _tests_pass_row(agents_text)
    if not row:
        return ["AGENTS.md has no 'Tests pass on every push and PR' row"]
    cited = re.findall(r"`([^`]+)`", row)
    wf_cited = [p for p in cited if p.endswith((".yml", ".yaml"))]
    if not wf_cited:
        errors.append("CI row must cite a workflow file in backticks")
        return errors
    tracked = set()
    wf_dir = root / ".github" / "workflows"
    if wf_dir.is_dir():
        tracked = {str(p.relative_to(root)) for p in wf_dir.glob("*.yml")} | {
            str(p.relative_to(root)) for p in wf_dir.glob("*.yaml")
        }
    for path in wf_cited:
        if path not in tracked and not (root / path).is_file():
            errors.append(f"AGENTS.md cites {path} but that file does not exist")
            continue
        if tracked and path not in tracked:
            errors.append(
                f"AGENTS.md cites {path}, but the active workflow is {sorted(tracked)}"
            )
            continue
        wf = (root / path).read_text()
        runs = [m.group(1).strip() for m in re.finditer(r"(?m)^\s*-\s*run:\s*(.+)$", wf)]
        pytest_runs = [r for r in runs if "pytest" in r]
        if not pytest_runs:
            errors.append(f"{path} does not run pytest")
        for cmd in pytest_runs:
            if cmd not in row:
                errors.append(
                    f"AGENTS.md CI row must mention the workflow command `{cmd}`"
                )
        install_runs = [r for r in runs if "pip install" in r]
        for cmd in install_runs:
            if cmd not in row:
                errors.append(
                    f"AGENTS.md CI row must mention the workflow install command `{cmd}`"
                )
    return errors


def test_documented_ci_matches_workflow():
    errors = ci_doc_errors(AGENTS.read_text())
    assert not errors, "; ".join(errors)


def test_stale_ci_row_at_c46db63_fails():
    # Fixture is the file as it stood at c46db63, after the workflow move.
    # CI checkouts are shallow, so this must not depend on git history.
    errors = ci_doc_errors(STALE_FIXTURE.read_text())
    assert errors, "expected the post-move AGENTS.md wording to fail this check"
    assert any("ci/github-ci.yml" in e for e in errors), errors


def test_stale_ci_fixture_matches_git_history():
    hist = subprocess.run(
        ["git", "show", f"{STALE_SHA}:docs/agents/AGENTS.md"],
        cwd=ROOT, capture_output=True,
    )
    if hist.returncode != 0:
        return  # shallow clone; the wording test still runs against the fixture
    assert STALE_FIXTURE.read_bytes() == hist.stdout
