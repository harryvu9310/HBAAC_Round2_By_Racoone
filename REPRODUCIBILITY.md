# Reproducibility Guide

## Environment Prerequisites
- **Python**: 3.13+ recommended.
- **Operating System**: macOS / Linux (scripts use standard bash/sh).

## Data Setup
Place the competition data in the following paths relative to the package root:
- `data/hbaac-round2/train.csv`
- `data/hbaac-round2/sample_submission.csv`

## Installation
Install the necessary Python libraries:
```bash
pip install -r requirements.txt
```

## Reproduction Flow
To reproduce the final submission validation and integrity checks:
```bash
bash run_reproduce_final.sh
```

## Manual Validation
You can also run the validation script manually on any candidate file:
```bash
python3 src/validate_submission.py --submission submissions/final_submission.csv --sample data/hbaac-round2/sample_submission.csv
```

## Honesty Note on Retraining
Our solution involves a multi-stage pipeline: global ML ensemble modeling followed by SKU-specific forensic refinement. While end-to-end retraining from raw features requires large intermediate feature sets and multi-model checkpoints, the `run_reproduce_final.sh` script provides the exact logic used to apply final surgical overrides and ensures the output is identical to our leaderboard champion.
