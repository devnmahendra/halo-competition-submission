# Halo Competition Submission — CloudOps Diagnostic Intelligence (CDI)

> Staging scaffold for a reproducible Halo Competition 2026 **post-training** project.  
> Vertical slice: **CrashLoopBackOff only**. No training results claimed in this README.

## 1. Project Overview

| Field | Details |
|---|---|
| Project Name | CloudOps Diagnostic Intelligence (CDI) |
| Competition | Halo Competition 2026 |
| Track | Post-training (`ft-*`) — **recommended `ft-hf` (pending human confirmation)** |
| Team | TBD |
| Status | SETUP / scaffold — not SETUP_VERIFIED on official Halo tree |
| Repository | https://github.com/devnmahendra/halo-competition-submission |
| Model | TBD (not published) |
| Dataset | TBD (not published; `data/` empty of incidents) |

### Problem Statement

Cloud operators facing Kubernetes **CrashLoopBackOff** need investigations that ground root-cause claims in operational evidence, separate facts from inferences, surface unknowns, and propose only safe read-only next steps.

### Proposed Solution

Fine-tune a Halo-supported Hub model (default recommendation: Qwen3 LoRA/QLoRA under `ft-hf`) to emit a structured diagnostic report for CrashLoopBackOff bundles. Official Halo submission artifacts (`competition/submission.yaml`, `base_commit`, public fork + App) must live in the Halo work tree from `competition/setup.sh`; this repository is a CDI project scaffold and mirror target.

## 2. Key Contributions

- **Technical Innovation:** Structured CloudOps diagnostics (facts / inferences / hypotheses / unknowns) with evidence references.
- **Performance:** Not measured yet — baseline and fine-tuned scores intentionally left TBD.
- **Reproducibility:** `reproduce.sh` validates schema stubs only until training/eval exist.
- **Evaluation:** Acceptance criteria stubs in `evals/acceptance_crashloop.yaml` (unmeasured).
- **Open Artifacts:** None published yet (policy: human approval before HF push).

## 3. System Architecture

```text
          CrashLoopBackOff evidence bundle
                        |
                        v
                 CDI prompt + schema
                        |
                        v
              Base or fine-tuned model
                        |
                        v
            DiagnosticReport (structured)
                        |
          +-------------+-------------+
          |             |             |
          v             v             v
     Acceptance     Evidence      Independent
      criteria      grounding      verification
```

Halo SFT/LoRA training runs only from the official private Halo checkout — not from this SETUP stage.

## 4. Repository Structure

```text
halo-competition-submission/
├── configs/                 # CDI-local config stubs (not Halo recipes yet)
├── data/                    # Empty of incidents; see data/README.md
├── src/cdi/                 # Schema + prompt stubs
├── scripts/                 # Schema smoke checks
├── evals/                   # Acceptance criteria stubs
├── trajectories/            # Placeholder for sanitized agent sessions
├── benchmarks/              # Placeholder for future measurements
├── tests/
├── docs/                    # CrashLoopBackOff scope + setup status
├── reproduce.sh
├── requirements.txt
├── pyproject.toml
├── .gitignore
├── .env.example
└── README.md
```

## 5. Technical Methodology

### Baseline

Original-model baseline on held-out CrashLoopBackOff eval — **not run**. Numbers will be recorded only after a real eval.

### Proposed Method

SFT (LoRA or QLoRA) via Halo on legitimate CrashLoopBackOff diagnostic examples, preserving train/eval split hygiene.

### Optimization / Training Strategy

Pending human confirmation of track (`ft-hf` recommended), base model Hub ID, and GPU path (Hopper/Blackwell via Modal, HuggingFace Jobs, or own hardware). **No `whitehalo launch` in SETUP.**

### Reproducibility

Documented configs and versioned dependencies will accompany training. Until then, `bash reproduce.sh` only checks environment/schema stubs.

## 6. Environment Requirements

| Component | Version / Specification |
|---|---|
| Python | >= 3.12 |
| PyTorch | Provided by Halo image when training (not installed here) |
| CUDA / ROCm | Halo-supported Hopper/Blackwell hosts |
| GPU | TBD — H100 / H200 / B200 / B300 / RTX 6000 PRO (unconfirmed) |
| Operating System | Linux x86_64 for Halo launches |
| Dependencies | requirements.txt (schema/eval stubs) |

## 7. Installation

```bash
git clone https://github.com/devnmahendra/halo-competition-submission
cd halo-competition-submission
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

## 8. Reproduction

```bash
bash reproduce.sh
```

Current workflow:

1. Validate Python version.
2. Import CDI schema.
3. Confirm acceptance criteria stub file exists.

It does **not** retrieve datasets, launch training, or print invented metrics.

## 9. Model and Dataset

### Model

- HuggingFace: TBD (private while working; public only at final submit with approval)
- Base Model: TBD (recommend Qwen3 family under `ft-hf`)
- Model Version: TBD
- License: Follows base model

### Dataset

- HuggingFace: TBD
- Dataset Version: TBD
- Source: Legitimate operational / documented sources only — no fabricated incidents in git
- License: TBD per source
- Processing: TBD (`dataset_code` path will be recorded in Halo manifest)

## 10. Evaluation and Results

### Performance Comparison

| Metric | Baseline | Proposed | Improvement |
|---|---:|---:|---:|
| Root-cause correctness | TBD | TBD | TBD |
| Evidence grounding | TBD | TBD | TBD |
| Unsupported claim rate | TBD | TBD | TBD |
| Schema validity | TBD | TBD | TBD |
| Evaluation Score | TBD | TBD | TBD |

No results are reported until baseline and independent evaluation runs complete.

### Evaluation Methodology

See `evals/acceptance_crashloop.yaml`. Halo judges will rerun a single `eval_command` on base vs fine-tuned model (3 seeds) once the official manifest is filled.

### Generalization and Limitations

Held-out / fresh-item evaluation required. Slice limited to CrashLoopBackOff.

## 11. Trajectories and Experiment Records

```text
trajectories/
├── examples/
└── final/
```

Sensitive information and credentials are excluded. No archives attached in SETUP.

## 12. Benchmarking

```text
benchmarks/
├── baseline/
├── optimized/
└── reports/
```

Empty pending real measurements.

## 13. Security and Compliance

- No credentials or secrets are committed.
- No public HuggingFace artifacts claimed.
- Trajectories will be scanned before attach.
- Official Halo private copy stays private until results are out.
- Fabricated data and invented GPU credits are forbidden.

## 14. Limitations

- Official Halo `setup.sh` private copy / `work` branch / filled `base_commit` not verified from this worker.
- Track ID, team name, and GPU credits path require human confirmation.
- This staging repo alone is not a complete Halo submission.

## 15. Team

| Contributor | Responsibility |
|---|---|
| TBD | Team lead / Halo setup |
| CDI Orchestrator | Stage gates |
| Data and Evaluation | Schema, datasets, evals |
| Training | Halo SFT LoRA/QLoRA (after SETUP_VERIFIED) |
| Independent Verification | Held-out scoring |
| Release | Artifacts + human publish gate |

## 16. Acknowledgements

We acknowledge WhiteCircle, the Halo project and all third-party tools, datasets, models and contributors used in this submission.

## 17. Licensing

- Halo modifications: Halo License.
- Independent code and artifacts: Apache-2.0.
- Trained models: Applicable base model license.
- Third-party assets: Their respective licenses and terms.

See the competition terms for the complete conditions.

---

**Halo Competition 2026 | WhiteCircle**

*Build. Measure. Reproduce. Improve.*
