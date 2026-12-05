"""One owner per helper. Two top-level functions with the same body (names, argument names,
annotations and docstrings ignored) must be one shared function instead.

`slug` and `cost` were copied into generate/synth.py, adversarial.py and dev_hard.py, and
extract/__init__.py imported `slug` from a data generator. They now live in media_recon/util.py.
"""
import ast
import subprocess
from collections import defaultdict
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


class _Normalize(ast.NodeTransformer):
    def __init__(self, params: dict[str, str]):
        self.params = params

    def visit_Name(self, node):
        return ast.copy_location(ast.Name(id=self.params.get(node.id, node.id), ctx=node.ctx), node)


def _fingerprint(fn: ast.FunctionDef) -> str:
    params = {a.arg: f"_p{i}" for i, a in enumerate(fn.args.args)}
    body = list(fn.body)
    if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant) \
            and isinstance(body[0].value.value, str):
        body = body[1:]
    norm = _Normalize(params).visit(ast.Module(body=body, type_ignores=[]))
    return f"{len(fn.args.args)}|{ast.dump(norm)}"


def _python_files() -> list[str]:
    try:
        out = subprocess.run(["git", "ls-files", "*.py"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        pytest.skip("not a git checkout")
    return [p for p in out.split() if not p.startswith("tests/")]


def test_no_duplicate_top_level_helpers():
    seen = defaultdict(list)
    for rel in _python_files():
        for node in ast.parse((ROOT / rel).read_text(), filename=rel).body:
            if isinstance(node, ast.FunctionDef):
                seen[_fingerprint(node)].append(f"{rel}::{node.name}")
    dupes = [sorted(v) for v in seen.values() if len(v) > 1]
    assert not dupes, (f"Identical helpers defined in several places: {dupes}. "
                       "Keep one in a shared module such as media_recon/util.py and import it.")
