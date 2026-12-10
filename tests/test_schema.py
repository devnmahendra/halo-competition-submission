from cdi.schema import Claim, ClaimKind, DiagnosticReport, EvidenceRef, NextStep


def test_minimal_report_validates():
    report = DiagnosticReport(
        summary="Pod in CrashLoopBackOff; cause not yet established.",
        facts=[
            Claim(
                kind=ClaimKind.FACT,
                statement="Container restarts observed",
                evidence=[EvidenceRef(source="events", locator="event:BackOff")],
            )
        ],
        unknowns=[
            Claim(kind=ClaimKind.UNKNOWN, statement="Exit code not present in bundle")
        ],
        next_steps=[
            NextStep(
                action="kubectl describe pod <name> -n <ns>",
                rationale="Collect exit code and probe failures",
                read_only=True,
            )
        ],
    )
    assert report.incident_family == "CrashLoopBackOff"
    assert report.root_cause is None
