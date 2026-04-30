"""Lightweight autograding contract tests.

These tests do not try to prove that the student's tests are perfect.
They check that the submission uses the required Hypothesis concepts.
"""

from __future__ import annotations

import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def _source(filename: str) -> str:
    return (ROOT / filename).read_text(encoding="utf-8")


def _tree(filename: str) -> ast.AST:
    return ast.parse(_source(filename), filename=filename)


def _decorator_name(decorator: ast.AST) -> str:
    if isinstance(decorator, ast.Call):
        decorator = decorator.func
    if isinstance(decorator, ast.Name):
        return decorator.id
    if isinstance(decorator, ast.Attribute):
        return decorator.attr
    return ""


def _has_decorated_function(filename: str, decorator_name: str) -> bool:
    tree = _tree(filename)
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            if any(_decorator_name(dec) == decorator_name for dec in node.decorator_list):
                return True
    return False


def _has_class_subclassing(filename: str, base_name: str) -> bool:
    tree = _tree(filename)
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):
            for base in node.bases:
                if isinstance(base, ast.Name) and base.id == base_name:
                    return True
                if isinstance(base, ast.Attribute) and base.attr == base_name:
                    return True
    return False


def _assert_count(filename: str) -> int:
    return sum(isinstance(node, ast.Assert) for node in ast.walk(_tree(filename)))


def _must_not_contain_placeholder(filename: str) -> None:
    source = _source(filename)
    assert "NotImplementedError" not in source, f"{filename} still contains a placeholder"


def test_easy_solution_shape():
    filename = "test_01_easy_reverse.py"
    source = _source(filename)

    _must_not_contain_placeholder(filename)
    assert _has_decorated_function(filename, "given"), "Use @given for the easy task"
    assert "st.lists" in source, "Use st.lists(...) for generated lists"
    assert "st.integers" in source, "Use st.integers() for list elements"
    assert "reverse_twice" in source, "Test the provided reverse_twice function"
    assert _assert_count(filename) >= 1, "Write at least one assertion"


def test_medium_solution_shape():
    filename = "test_02_medium_normalize_tags.py"
    source = _source(filename)

    _must_not_contain_placeholder(filename)
    assert _has_decorated_function(filename, "given"), "Use @given for the medium task"
    assert "st.lists" in source, "Use st.lists(...) for generated lists"
    assert "st.text" in source, "Use st.text() for generated strings"
    assert "normalize_tags" in source, "Test the provided normalize_tags function"
    assert _assert_count(filename) >= 4, "Check several properties, not just one"


def test_hard_solution_shape():
    filename = "test_03_hard_bank_account_stateful.py"

    _must_not_contain_placeholder(filename)
    assert _has_class_subclassing(
        filename, "RuleBasedStateMachine"
    ), "Define a class that subclasses RuleBasedStateMachine"
    assert _has_decorated_function(filename, "rule"), "Use at least one @rule"
    assert _has_decorated_function(filename, "invariant"), "Use at least one @invariant"
    assert _assert_count(filename) >= 3, "Stateful test should include several assertions"
