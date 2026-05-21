# Project Modeling Timeline

The evolution of the Racoone solution followed a structured five-phase development lifecycle.

## Phase 1: Foundation & Data Audit
**Focus**: Schema validation and baseline establishment.
- Audited the hierarchy and profit-weight distribution.
- Established a robust Mean/Median baseline to quantify the noise floor.
- Verified time-series continuity across the 2012-2022 training window.

## Phase 2: Ensemble Architecture
**Focus**: Machine Learning pipeline development.
- Implemented profit-weighted GBDT training (XGBoost, LightGBM, CatBoost).
- Engineered a 22-feature set focused on temporal and seasonal signals.
- Optimized ensemble blending using Nelder-Mead search on local validation MAE.

## Phase 3: Strategic Regime Analysis
**Focus**: Addressing systematic errors in high-weight SKUs.
- Identified "smoothing" failure in global models for Top-Weight items.
- Developed the Phase 2 Regime Correction layer to capture recent 28-day trend shifts.
- Established the `v14` champion (LB 0.49543) as the primary stability anchor.

## Phase 4: Tier-2 Growth Refinement
**Focus**: Forensic SKU audits and surgical optimization.
- Conducted deep-dive audits on SKUs ranked 3-80 by profit weight.
- Identified high-confidence growth signals in newly trending items.
- Implemented defensive offsets for decaying items to maintain volume neutrality.

## Phase 5: Final Selection & Ablation Study
**Focus**: Controlled consolidation and risk management.
- Performed component ablation (v32) to verify the necessity of every surgical override.
- Tested high-risk boundary conditions (v35) and identified the limits of Tier-1 elasticity.
- Selected **v33** as the final champion for its optimal balance of growth capture and risk mitigation.
