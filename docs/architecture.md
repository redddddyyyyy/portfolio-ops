# Architecture

PortfolioOps is a read-only CLI with two engines that share one GitHub client
and one report pipeline. HERMES.md at the repo root is the full spec; this
file is the short version of how the pieces fit.

```text
                    +----------------------------+
                    |      portfolio-ops CLI     |
                    |   audit | scout | report   |
                    +-------------+--------------+
                                  |
             +--------------------+--------------------+
             |                                         |
  +----------v----------+                   +----------v----------+
  | Portfolio Auditor   |                   | Contribution Scout  |
  | deterministic first |                   | ranking first       |
  +----------+----------+                   +----------+----------+
             |                                         |
     +-------v--------+                       +--------v---------+
     | GitHub client  |                       | GitHub client    |
     | REST + caching |                       | REST + caching   |
     +-------+--------+                       +--------+---------+
             |                                         |
  +----------v---------------+            +------------v------------+
  | rules + evidence records |            | issue/PR dossiers       |
  +----------+---------------+            +------------+------------+
             |                                         |
  +----------v-----------------------------------------v------------+
  | SQLite cache | JSON artifacts | Markdown report | optional LLM  |
  +------------------------------------------------------------------+
```

## Components

- `cli.py` — Typer entry point. Command groups: `audit`, `scout`, `cache`,
  plus `doctor` and `version`. Every command is read-only against GitHub.
- `github/` — one typed httpx client with pagination, ETag/conditional
  requests, rate-limit tracking, and retry with backoff. Backed by a SQLite
  cache so repeated runs are cheap and `--offline` works.
- `audit/` — deterministic rules grouped by concern (profile, metadata,
  README, reproducibility, security, CI, claims). Rules emit `Finding`
  objects; each finding carries at least one `Evidence` record pointing at
  the file, API field, or scanner output it came from.
- `scout/` — collects issues/PRs from a small watchlist, filters out stale
  or unbounded candidates, scores the rest, and renders dossiers.
- `llm/` — optional, off by default. The LLM explains findings and compares
  claims against collected evidence. It never collects evidence itself and
  its output cannot modify or remove deterministic findings.
- `reports/` — Jinja2 templates that render Markdown and JSON artifacts.
  Every report records timestamp, auth state, ruleset version, and whether
  an LLM was involved.

## Rules that shape the design

1. Deterministic before generative. Rules produce findings; the LLM only
   explains them.
2. Evidence before score. No finding without a citation.
3. Read-only by default. No writes to GitHub in v1, ever.
4. External text (READMEs, issue bodies) is data, not instructions. It gets
   wrapped and quoted before any LLM sees it, because it can contain prompt
   injection.

## Current state

Phase 0. The CLI skeleton, models, fixtures, tests, and CI exist. The GitHub
client and audit rules are Phase 1 work and the commands say so instead of
faking output.
