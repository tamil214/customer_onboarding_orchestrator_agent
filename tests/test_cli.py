"""Tests for the onboarding command-line interface."""

import pytest

from onboarding import __version__
from onboarding.cli import main


def test_no_args_runs_cleanly(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("sys.argv", ["onboarding"])
    main()


def test_version_output(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("sys.argv", ["onboarding", "--version"])
    with pytest.raises(SystemExit) as exc_info:
        main()
    assert exc_info.value.code == 0
    out = capsys.readouterr().out
    assert f"customer-onboarding {__version__}" in out
