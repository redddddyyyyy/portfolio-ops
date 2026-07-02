"""Finding schema contract tests (HERMES.md section 5)."""

import pytest
from pydantic import ValidationError

from portfolio_ops.models import Evidence, Finding, FindingStatus, Severity


def make_finding(**overrides: object) -> Finding:
    base: dict[str, object] = {
        "id": "POPS-README-006",
        "severity": "high",
        "category": "reproducibility",
        "title": "No verified quick-start command",
        "repository": "redddddyyyyy/campus-risk-cv",
        "evidence": [
            {"kind": "file", "path": "README.md", "section": "Installation", "excerpt": "..."}
        ],
        "why_it_matters": "A reviewer cannot validate the project quickly.",
        "required_action": "Add a tested quick-start path and CI smoke test.",
        "confidence": 0.95,
        "ruleset_version": "0.1.0",
    }
    base.update(overrides)
    return Finding.model_validate(base)


def test_valid_finding_round_trips() -> None:
    finding = make_finding()
    assert finding.severity is Severity.high
    assert finding.status is FindingStatus.heuristic
    dumped = finding.model_dump_json()
    assert Finding.model_validate_json(dumped) == finding


def test_finding_requires_evidence() -> None:
    with pytest.raises(ValidationError):
        make_finding(evidence=[])


def test_finding_id_format_enforced() -> None:
    with pytest.raises(ValidationError):
        make_finding(id="not-a-valid-id")


def test_confidence_bounds_enforced() -> None:
    with pytest.raises(ValidationError):
        make_finding(confidence=1.5)


def test_evidence_kinds_are_free_form() -> None:
    evidence = Evidence(kind="api_field", api_field="license", url="https://api.github.com/...")
    assert evidence.kind == "api_field"
