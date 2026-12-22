# Swiggy Care Copilot

## Overview
A local, synthetic-data customer-support capstone demonstrating refund-risk scoring, ticket triage, policy retrieval, tool use, conversational memory and a FastAPI interface. It is not connected to Swiggy and must not be used to make real refund decisions.

## Setup
Use Python 3.11 or 3.12. From the repository root:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## How to reproduce
```powershell
python src/generate_data.py
uvicorn app:app --reload
```
For the complete pipeline, run `python run_pipeline.py` after installing requirements. Reports are generated from the current run where supported.

## Repository layout
`data/raw` immutable generated inputs; `data/processed` cleaned/features; `src` implementation; `models` serialized models; `prompts` system prompt; `docs` audit and evaluation reports.

## Versions used
See `requirements.txt`; Python 3.11+ recommended.

## Results summary
Populate from `docs/modelling_report.md`, `docs/text_report.md` and `docs/rag_report.md` after running the pipeline. Do not treat unexecuted metrics as results.

## Model card
Intended use: educational support triage on synthetic examples. Out of scope: automated refunds, production customer decisions, safety adjudication. Training data is synthetic and may not represent real customers. Evaluate precision/recall, calibration, segment gaps and drift before any use. Human review is required for consequential actions.

## Monitoring and retraining
Monitor weekly: (1) refund-risk prevalence and score drift; trigger review if PSI > 0.2, (2) precision/recall on adjudicated cases; retrain if recall drops >10 percentage points, (3) city-tier precision/recall gaps; investigate absolute gap >0.10. Retrain only after data-quality review and fresh holdout evaluation.

## Versioning
Use Git for source and report history. For production-sized datasets/models, DVC or an equivalent artifact store would bind each model to a data version; a model without its training-data version is not reproducible.

## Responsible AI checklist
- Representativeness: not met; synthetic sample only.
- Missingness/outliers: addressed in cleaning; retain and flag high values.
- Bias: segment metrics required; small subgroup counts limit conclusions.
- CV stability: report mean and standard deviation.
- Explainability: report coefficients and feature importance where available.
- Privacy: synthetic identifiers; never use real personal data in this demo.
- Human oversight: required for refunds and food-safety cases.
- Monitoring: drift and performance triggers defined above.
