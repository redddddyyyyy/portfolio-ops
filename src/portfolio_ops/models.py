"""Core data models. See HERMES.md section 5 for the finding schema contract."""

from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, Field


class Severity(str, Enum):
    critical = "critical"
    high = "high"
    medium = "medium"
    low = "low"
    info = "info"


class FindingStatus(str, Enum):
    """How a finding was established. Scanner output is never 'verified' by itself."""

    verified = "verified"
    heuristic = "heuristic"
    review_needed = "review_needed"
    not_available = "not_available"


class Evidence(BaseModel):
    """A single piece of evidence backing a finding.

    Every finding must cite at least one of these. kind examples:
    "file", "api_field", "scanner", "link", "profile_field".
    """

    kind: str
    path: str | None = None
    section: str | None = None
    api_field: str | None = None
    url: str | None = None
    excerpt: str | None = None


class Finding(BaseModel):
    """An audit finding, per the schema in HERMES.md section 5."""

    id: str = Field(pattern=r"^POPS-[A-Z]+-\d{3}$")
    severity: Severity
    category: str
    title: str
    repository: str | None = None
    evidence: list[Evidence] = Field(min_length=1)
    why_it_matters: str
    required_action: str
    status: FindingStatus = FindingStatus.heuristic
    confidence: float = Field(ge=0.0, le=1.0)
    ruleset_version: str
