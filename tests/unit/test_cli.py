"""CLI smoke tests. No network, no token required."""

from typer.testing import CliRunner

from portfolio_ops import __version__
from portfolio_ops.cli import NOT_IMPLEMENTED_EXIT, app

runner = CliRunner()


def test_help_works() -> None:
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "read-only" in result.output.lower()


def test_version() -> None:
    result = runner.invoke(app, ["version"])
    assert result.exit_code == 0
    assert result.output.strip() == __version__


def test_doctor_runs_without_token(monkeypatch) -> None:  # type: ignore[no-untyped-def]
    monkeypatch.delenv("GITHUB_TOKEN", raising=False)
    result = runner.invoke(app, ["doctor"])
    assert result.exit_code == 0
    assert "public-data mode" in result.output
    assert "fixtures available: yes" in result.output


def test_doctor_never_prints_token(monkeypatch) -> None:  # type: ignore[no-untyped-def]
    fake = "ghp_fixture_not_a_real_token"
    monkeypatch.setenv("GITHUB_TOKEN", fake)
    result = runner.invoke(app, ["doctor"])
    assert result.exit_code == 0
    assert fake not in result.output
    assert "github token present: yes" in result.output


def test_audit_user_is_stubbed_with_nonzero_exit() -> None:
    result = runner.invoke(app, ["audit", "user", "--user", "redddddyyyyy"])
    assert result.exit_code == NOT_IMPLEMENTED_EXIT


def test_scout_run_is_stubbed_with_nonzero_exit() -> None:
    result = runner.invoke(app, ["scout", "run", "--config", "config/targets.yaml"])
    assert result.exit_code == NOT_IMPLEMENTED_EXIT
