"""An installed command must not need a package that only the `dev` extra installs."""

import subprocess
import sys
from importlib.metadata import distribution, packages_distributions
from pathlib import Path

import pytest
from packaging.requirements import Requirement
from packaging.utils import canonicalize_name

from hsn_kit.metadata import DISTRIBUTION_NAME

_IMPORT_WITHOUT = """
import importlib, sys
module, *hidden = sys.argv[1:]
sys.modules.update(dict.fromkeys(hidden))
importlib.import_module(module)
"""
"""Imports a module as if the hidden packages were not installed."""
_COMMANDS = {entry.name: entry.module for entry in distribution(DISTRIBUTION_NAME).entry_points}


def _runtime_distributions() -> set[str]:
    """Return the project and everything that installs with it when no extra is named."""
    found: set[tuple[str, str]] = set()
    pending = [(canonicalize_name(DISTRIBUTION_NAME), "")]
    while pending:
        name, extra = pending.pop()
        if (name, extra) in found:
            continue
        found.add((name, extra))
        for text in distribution(name).requires or ():
            required = Requirement(text)
            if required.marker is None or required.marker.evaluate({"extra": extra}):
                pending += [
                    (canonicalize_name(required.name), wanted) for wanted in ("", *required.extras)
                ]
    return {name for name, _ in found}


@pytest.mark.parametrize("module", _COMMANDS.values(), ids=_COMMANDS.keys())
def test_a_command_starts_without_the_development_packages(module: str) -> None:
    runtime = _runtime_distributions()
    hidden = [
        name
        for name, owners in packages_distributions().items()
        if runtime.isdisjoint(map(canonicalize_name, owners))
    ]

    completed = subprocess.run(
        [sys.executable, "-c", _IMPORT_WITHOUT, module, *hidden],
        capture_output=True,
        text=True,
        check=False,
    )

    assert "pytest" in hidden
    assert completed.returncode == 0, completed.stderr


def test_installed_identity_and_console_scripts() -> None:
    assert _COMMANDS == {"hsn-kit": "hsn_kit.cli", "hsn-kit-plan": "hsn_kit.quality.plan_summary"}
    from hsn_kit import project_info

    info = project_info()
    assert info.version == distribution("hsn-kit").version
    program = Path(sys.executable).with_name("hsn-kit")
    result = subprocess.run([program, "info"], check=True, capture_output=True, text=True)
    assert result.stderr.strip() == f"hsn-kit {info.version} (hsn_kit)"


def test_installed_planner_accepts_a_plan_and_rejects_an_unknown_task(tmp_path: Path) -> None:
    from tests.quality._plan_fixture import write_project

    root = write_project(tmp_path)
    command = [Path(sys.executable).with_name("hsn-kit-plan"), "--root", root]
    status = subprocess.run(command, capture_output=True, text=True, check=True)
    assert "priority agent task: build-feature [feature]" in status.stderr
    error = subprocess.run(
        [*command, "task", "unknown"], capture_output=True, text=True, check=False
    )
    assert error.returncode == 1
    assert "no open task `unknown`" in error.stderr


def test_installed_import_keeps_its_types_for_consumers(tmp_path: Path) -> None:
    consumer = tmp_path / "consumer.py"
    consumer.write_text(
        "from typing import assert_type\n"
        "from hsn_kit import ProjectInfo, project_info\n"
        "assert_type(project_info(), ProjectInfo)\n"
        "assert_type(project_info().version, str)\n",
        encoding="ascii",
    )
    result = subprocess.run(
        [sys.executable, "-I", "-m", "mypy", "--strict", "--cache-dir", ".cache", consumer.name],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
