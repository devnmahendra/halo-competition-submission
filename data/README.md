# Data (CrashLoopBackOff only)

This directory is intentionally **empty of incident records**.

## Policy
- Do **not** commit fabricated Kubernetes incidents, synthetic ground truth, or placeholder JSONL presented as real eval data.
- Legitimate train / held-out eval sets will be added only after RESEARCH_COMPLETE with documented provenance, licenses, and duplicate checks.
- Large raw dumps stay out of git (see root `.gitignore`).

## Planned layout (when DATA_READY)
```text
data/
├── README.md          # this file
├── sources.md         # provenance (to be written by Data agent)
├── train/             # training split (gitignored content)
└── eval/              # held-out eval (gitignored content)
```

## Status
No datasets published. No HuggingFace dataset URL claimed.
