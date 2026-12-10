# CrashLoopBackOff vertical slice

## Scope
CDI investigates **Kubernetes CrashLoopBackOff** only until acceptance criteria pass. Other incident families are out of scope.

## Diagnostic contract
Outputs must separate:
- **Facts** — observed from evidence
- **Inferences** — justified conclusions
- **Hypotheses** — candidate causes under uncertainty
- **Unknowns** — missing evidence

Root-cause claims require evidence references. Next steps must be **read-only**.

## Competition note
Valid Halo post-training submission artifacts (`competition/submission.yaml`, `base_commit`, public fork + App) live in the official Halo work tree from `competition/setup.sh`, not only in this staging repository. See project store `internal/setup-audit.md`.

## Status
Schema and acceptance stubs only. No baseline metrics. No trained model. No published dataset.
