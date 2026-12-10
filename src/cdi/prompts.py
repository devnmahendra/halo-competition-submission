"""Prompt stubs for CrashLoopBackOff diagnostics. No model calls here."""

SYSTEM_CRASHLOOP = """You are a CloudOps diagnostic assistant.
Investigate Kubernetes CrashLoopBackOff only.
Separate facts, inferences, hypotheses, and unknowns.
Ground root-cause claims in operational evidence references.
Explain uncertainty. Suggest only safe read-only next steps.
Never invent evidence, metrics, or cluster state.
"""


def build_user_prompt(incident_bundle: str) -> str:
    """Wrap a caller-provided evidence bundle. Bundle content is not supplied by this repo yet."""
    return (
        "Investigate the following CrashLoopBackOff evidence bundle.\n"
        "Return a structured diagnostic with facts/inferences/hypotheses/unknowns.\n\n"
        f"{incident_bundle.strip()}\n"
    )
