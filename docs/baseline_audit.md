# Baseline audit (manual)

Date: 2026-07-02. Source: the public profile snapshot recorded in HERMES.md
(July 2026, logged-out view). This is the hand-written baseline the automated
auditor should be able to reproduce or beat by end of Phase 1. Nothing here
was verified against the live API at write time, so every item is marked
`review_needed` until the tool checks it.

## Findings and review candidates

### 1. POPS-PROFILE-001 — Portfolio narrative is broad (medium, review_needed)

The bio spans CV, ROS 2, planning, data pipelines, HPC, and agents. Each pin
is real work, but nothing ties them together. A recruiter skimming for an
autonomy or perception role has to do the connecting themselves.
Action: PortfolioOps itself is meant to become the unifying project; until
then, the bio and pins should lead with one primary story.

### 2. POPS-META-001 — License status unknown across pinned repos (medium, review_needed)

The snapshot does not record licenses for any of the six pinned repos.
Public code intended for reuse should carry one. The Phase 1 metadata rule
must check this per repo and cite the API field.

### 3. POPS-META-002 — Visible repo count may not match owner's count (info, review_needed)

Owner reports 23 repositories; a logged-out view may show fewer. Per
HERMES.md this is a visibility/scope artifact, not a bug. Reports must
record timestamp, auth state, and scope so this never reads as an
inconsistency accusation.

### 4. POPS-README-001 — No verified quick-start recorded for any pin (high, review_needed)

The baseline has no evidence that any pinned repo has a copy-paste command
that a stranger can run. This is the single highest-leverage fix for
credibility: one tested quick-start per repo, backed by a CI smoke test.

### 5. POPS-REPRO-001 — Dependency pinning status unknown (medium, review_needed)

No data on whether the Python repos ship lockfiles or pinned requirements.
The C/C++ repos need documented toolchain versions. Phase 2 checks this.

### 6. POPS-CI-001 — CI presence unknown across pins (medium, review_needed)

No workflow status was captured in the snapshot. Repos claiming benchmarks
(bst-sync-schemes-hpc) or model results (multispectral-habitat-segmentation)
benefit most from CI that reruns at least a smoke version of the claim.

### 7. POPS-SEC-001 — No secret-scanning baseline exists (high, review_needed)

The n8n-job-automation repo is workflow/automation code, the category most
likely to have once contained an API key or webhook URL. A local Gitleaks
pass (Phase 2, owner-selected clone only, redacted output) should establish
the baseline. If anything real turns up: revoke first, then clean history.

### 8. POPS-CLAIM-001 — "Reeds-Shepp analytic expansion" claim untested (medium, review_needed)

hybrid-astar-planner's claim is specific and checkable: reverse motion and
the claimed path primitives either appear in code and tests or they don't.
This is the seed entry in config/claims.example.yaml.

### 9. POPS-META-003 — Demo evidence unknown for CV repos (low, review_needed)

campus-risk-cv and the segmentation repo are visual by nature. The snapshot
records no screenshots, GIFs, or metric tables. Cheap to add, large effect
on a skimming reviewer.

## What Phase 1 must do with this list

Reproduce items 2, 3, 6, and the metadata half of 9 automatically, with API
evidence attached. Items 4, 5, 7, and 8 need Phase 2–3 machinery. Item 1
stays a human judgment the tool can inform but not decide.
