# HBAAC Round 2 Final Solution - Team Racoone

This repository contains the final solution package for HBAAC Round 2, a large-scale SKU-level sales forecasting competition.

## 1. Executive Summary
Our solution delivers high-accuracy daily forecasts for the 56-day competition horizon using a multi-stage refinement pipeline. By combining a profit-weighted machine learning ensemble with a surgical regime-correction layer focused on high-leverage SKUs, we achieved a public leaderboard score of **0.49420**.

## 2. Package Contents
- `SOLUTION_REPORT.md`: Comprehensive documentation of the modeling methodology, insights, and ablation studies.
- `README.md`: This overview file.
- `REPRODUCIBILITY.md`: Detailed environment setup and execution instructions.
- `FINAL_SUBMISSION_DECISION.md`: Data-driven rationale for the final selection.
- `requirements.txt`: Standardized Python dependencies.
- `run_reproduce_final.sh`: Automated orchestration script for validation and checksums.
- `src/`: Core Python library for validation and utility functions.
- `submissions/`: Directory containing the final champion and backup submissions.
- `reports/`: Audit trail including modeling timeline and score summaries.
- `CHECKSUMS.txt`: Integrity hashes for all deliverables.

## 3. Final Model Selection
- **Primary Champion**: `submissions/champion_v2_33_controlled_tier2_all_in.csv` (LB: **0.49420**)
- **Backup Strategy**: `submissions/champion_v2_34_final_controlled_tier2_growth_push.csv` (LB: 0.49420)

## 4. Quick Start: Validation
To verify the integrity and format of the final submission:
```bash
python3 src/validate_submission.py \
    --submission submissions/champion_v2_33_controlled_tier2_all_in.csv \
    --sample data/hbaac-round2/sample_submission.csv
```

## 5. Reproduction Flow
The full pipeline can be verified using the provided automation script:
```bash
bash run_reproduce_final.sh
```
*Requirement: Place the official training dataset (`train.csv`) in `data/hbaac-round2/` before execution.*
