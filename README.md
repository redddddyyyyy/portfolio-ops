# portfolio-ops

Evidence-driven GitHub portfolio auditor and open-source contribution scout.

**Status: early stage (Phase 0 of 6).** The CLI skeleton, data models,
fixtures, and CI exist. The audit and scout engines are not implemented yet,
and the commands say so rather than producing fake output.

**Read-only by design.** This tool queries public GitHub data and scans
local clones you explicitly select. It never creates PRs, comments, pushes,
or changes any GitHub setting. See [HERMES.md](HERMES.md) for the full spec
and non-goals.

## What it will do

1. **Audit** a GitHub profile and selected repos for credibility,
   reproducibility, and security posture — every finding backed by a cited
   piece of evidence (file path, API field, or scanner output).
2. **Scout** a small robotics/AI open-source watchlist and rank issues/PRs
   by fit, bounded scope, and maintainer activity, producing short dossiers.

Deterministic rules come first. An optional LLM layer (off by default)
explains findings; it never invents them.

## Quick start (fixture mode, no credentials)

Requires Python 3.10+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run portfolio-ops --help
uv run portfolio-ops doctor
uv run pytest
```

No GitHub token is needed for any of the above. When the Phase 1 client
lands, a fine-grained read-only token via the `GITHUB_TOKEN` env var raises
rate limits; see `.env.example`.

## Development

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run pytest
```

CI runs the same four steps on every push.

## Layout

- `src/portfolio_ops/` — CLI, models, config (engines land in Phase 1+)
- `config/` — example watchlist and claim-registry files
- `tests/` — unit tests and sanitized API fixtures
- `docs/` — [architecture](docs/architecture.md) and the
  [manual baseline audit](docs/baseline_audit.md) the tool must reproduce
- `HERMES.md` — the build spec and source of truth for scope

## What this tool does not guarantee

A score here is descriptive, not a hiring prediction. Scanner output can be
wrong in both directions. Public API data can be stale or scope-limited.
The reports say which data source and auth state they used.
