"""Structured diagnostic schema stubs for CrashLoopBackOff.

Fields mirror the project DoD: facts / inferences / hypotheses / unknowns.
No sample incident payloads are embedded here.
"""

from __future__ import annotations

from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class ClaimKind(str, Enum):
    FACT = "fact"
    INFERENCE = "inference"
    HYPOTHESIS = "hypothesis"
    UNKNOWN = "unknown"


class EvidenceRef(BaseModel):
    """Pointer into operational evidence (log line, event, describe output, etc.)."""

    source: str = Field(..., description="Evidence channel, e.g. kubectl_describe, events, logs")
    locator: str = Field(..., description="Stable locator within the source (not free-form prose)")
    excerpt: str | None = Field(None, description="Optional short excerpt; omit secrets")


class Claim(BaseModel):
    kind: ClaimKind
    statement: str
    confidence: float | None = Field(
        None,
        ge=0.0,
        le=1.0,
        description="Optional calibrated confidence; null if not estimated",
    )
    evidence: list[EvidenceRef] = Field(default_factory=list)
    unsupported: bool = Field(
        False,
        description="True when the statement is not grounded in attached evidence",
    )


class NextStep(BaseModel):
    """Safe, read-only follow-up only — no mutate/delete/exec into production."""

    action: str
    rationale: str
    read_only: bool = True


class DiagnosticReport(BaseModel):
    """Model output schema for a single CrashLoopBackOff investigation."""

    incident_family: str = Field(
        "CrashLoopBackOff",
        description="Fixed to CrashLoopBackOff for this vertical slice",
    )
    summary: str
    facts: list[Claim] = Field(default_factory=list)
    inferences: list[Claim] = Field(default_factory=list)
    hypotheses: list[Claim] = Field(default_factory=list)
    unknowns: list[Claim] = Field(default_factory=list)
    root_cause: Claim | None = None
    next_steps: list[NextStep] = Field(default_factory=list)
    raw: dict[str, Any] = Field(default_factory=dict, description="Optional unparsed extras")
