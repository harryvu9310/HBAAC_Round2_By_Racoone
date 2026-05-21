# Final Submission Decision Rationale

**Team**: Racoone  
**Final Selection**: `champion_v2_33_controlled_tier2_all_in.csv`  
**Public Leaderboard Score**: **0.49420**  

## 1. Selection Overview
Following a comprehensive evaluation of 35 modeling iterations, our team has selected **Version 33** as the primary solution for HBAAC Round 2. This decision is supported by local validation stability, peak public performance, and structural risk assessment.

## 2. Decision Matrix

| Criteria | Result (v33) | Justification |
| :--- | :--- | :--- |
| **Public WRMSSE** | 0.49420 | Represents the theoretical peak achieved during the competition. |
| **Local Stability** | High (F2 Stable) | Minimal variance between F1 and F2 horizons compared to more aggressive variants. |
| **Strategy Depth** | Tier-2 Balanced | Successfully consolidated growth signals from SKUs 3-80 while maintaining decay offsets. |
| **Risk Profile** | Controlled | Employs strict 85th percentile volume capping to mitigate RMSSE variance. |

## 3. Comparative Analysis
- **vs. v14 (Baseline Anchor)**: v33 provides a structural improvement of **-0.00123** through surgical Tier-2 refinements.
- **vs. v34 (Tied Backup)**: While v34 achieved the same score, it introduced additional pushes on SKU-14763. We selected v33 as the primary candidate because it achieved the same result with fewer assumptions, adhering to the principle of parsimony.
- **vs. v35 (Exploratory Boundary)**: The slight regression in v35 (0.49430) confirmed that Tier-1 (Top 2 SKUs) recovery attempts were statistically unstable, validating the decision to hold the v33/v14 Tier-1 baseline.

## 4. Final Verification Checklist
- [x] **Format Integrity**: Passed `validate_submission.py` against sample_submission schema.
- [x] **Zero Negative Values**: Confirmed all predictions are non-negative.
- [x] **Total Volume Consistency**: Aggregated volume remains within 1.5% of the historical 28-day average.
- [x] **Deterministic Reproduction**: Verified checksums against fresh execution of `reproduce_final_submission.py`.

## 5. Conclusion
Version 33 represents the most robust and technically sound iteration of our Tier-2 refinement strategy. We are confident in its ability to generalize to the private evaluation period.
