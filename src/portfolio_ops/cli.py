"""portfolio-ops CLI.

Phase 0 skeleton: command groups exist and `doctor` runs. The audit and
scout engines land in Phase 1 and Phase 4; until then those commands
explain themselves and exit nonzero rather than pretending to work.
"""

from __future__ import annotations

import sys

import typer

from portfolio_ops import __version__
from portfolio_ops.config import FIXTURES_DIR, load_settings

app = typer.Typer(
    name="portfolio-ops",
    help="Evidence-driven GitHub portfolio auditor and OSS contribution scout. Read-only.",
    no_args_is_help=True,
)

audit_app = typer.Typer(
    help="Audit a GitHub profile or repositories. (Phase 1)", no_args_is_help=True
)
scout_app = typer.Typer(
    help="Rank open-source contribution opportunities. (Phase 4)", no_args_is_help=True
)
cache_app = typer.Typer(help="Inspect or clear the local API cache.", no_args_is_help=True)

app.add_typer(audit_app, name="audit")
app.add_typer(scout_app, name="scout")
app.add_typer(cache_app, name="cache")

NOT_IMPLEMENTED_EXIT = 2


def _not_implemented(feature: str, phase: str) -> None:
    typer.echo(f"{feature} is not implemented yet (planned for {phase}).", err=True)
    raise typer.Exit(NOT_IMPLEMENTED_EXIT)


@app.callback()
def main() -> None:
    """PortfolioOps never writes to GitHub. All commands are read-only."""


@app.command()
def version() -> None:
    """Print the installed version."""
    typer.echo(__version__)


@app.command()
def doctor() -> None:
    """Check the local environment and report readiness. Never prints secrets."""
    settings = load_settings()
    checks = [
        ("python", f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"),
        ("github token present", "yes" if settings.token_present() else "no (public-data mode)"),
        ("fixtures available", "yes" if FIXTURES_DIR.is_dir() else "no"),
    ]
    for name, value in checks:
        typer.echo(f"{name}: {value}")


@audit_app.command("user")
def audit_user(
    user: str = typer.Option(..., "--user", help="GitHub username to audit."),
    out: str = typer.Option("artifacts", "--out", help="Output directory for reports."),
) -> None:
    """Audit a GitHub profile and its public repositories."""
    _not_implemented("audit user", "Phase 1")


@audit_app.command("repo")
def audit_repo(
    repo: str = typer.Option(..., "--repo", help="owner/name of the repository."),
    out: str = typer.Option("artifacts", "--out"),
) -> None:
    """Audit a single repository."""
    _not_implemented("audit repo", "Phase 1")


@scout_app.command("run")
def scout_run(
    config: str = typer.Option(..., "--config", help="Path to a targets.yaml watchlist."),
    out: str = typer.Option("artifacts", "--out"),
) -> None:
    """Collect and rank contribution candidates from the watchlist."""
    _not_implemented("scout run", "Phase 4")


@cache_app.command("status")
def cache_status() -> None:
    """Show cache location and size."""
    _not_implemented("cache status", "Phase 1")


if __name__ == "__main__":
    app()
