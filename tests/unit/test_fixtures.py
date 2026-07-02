"""Fixture-mode sanity: fixtures load without any token or network access."""

import json

from portfolio_ops.config import FIXTURES_DIR


def test_user_fixture_loads_and_is_sanitized() -> None:
    data = json.loads((FIXTURES_DIR / "github" / "user_redddddyyyyy.json").read_text())
    assert data["login"] == "redddddyyyyy"
    assert data["id"] == 0, "fixture must be sanitized (zeroed numeric id)"
    assert "_fixture_note" in data


def test_repos_fixture_matches_pinned_snapshot() -> None:
    repos = json.loads((FIXTURES_DIR / "github" / "repos_redddddyyyyy.json").read_text())
    names = {r["name"] for r in repos}
    assert "hybrid-astar-planner" in names
    assert "campus-risk-cv" in names
    assert len(repos) == 6


def test_fixtures_contain_no_secret_shaped_strings() -> None:
    for path in (FIXTURES_DIR / "github").glob("*.json"):
        text = path.read_text()
        for prefix in ("ghp_", "gho_", "ghu_", "ghs_", "github_pat_", "AKIA"):
            assert prefix not in text, f"secret-shaped string in {path.name}"
