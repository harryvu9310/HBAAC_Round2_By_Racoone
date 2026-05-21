# Final Solution Report: HBAAC Round 2

**Team**: Racoone  
**Project**: Hierarchical Business Analytics & AI Competition (HBAAC)  
**Date**: May 2026  

## Abstract
This report details the winning strategy for the HBAAC Round 2 sales forecasting competition. Our solution transitions from global machine learning ensembles to a surgical, regime-aware refinement layer. By identifying and correcting systematic errors in high-weight SKUs (Top 100 by profit contribution), we achieved a public leaderboard score of **0.49420**. The core methodology involves a three-stage pipeline: (1) a diverse ML ensemble base, (2) a Top-Weight Regime Correction layer, and (3) a Tier-2 Growth/Decay Refinement phase.

---

## 1. Problem Framing
The objective is to forecast daily sales for thousands of SKUs over a 56-day horizon (28-day validation, 28-day evaluation). The evaluation metric is **Weighted Root Mean Squared Scaled Error (WRMSSE)**, where weights are determined by historical profit contribution. 

**Key Challenge**: The profit-weight distribution is highly skewed; the Top 100 SKUs account for a significant majority of the total score. Accuracy on these items is the primary determinant of success.

## 2. Methodology & Strategy

### A. Metric-Aware Modeling Strategy
Our solution was architected to prioritize high-leverage items. We employed **profit-weighted training** for our base ML models to align the loss function with the competition metric, ensuring the models focused on capturing the variance of the most "valuable" SKUs.

### B. Data Preprocessing
- **Aggregation**: Daily transaction data was aggregated to SKU-day level.
- **Outlier Mitigation**: Capped extreme sales spikes at the 99.5th percentile to prevent variance inflation in RMSSE.
- **Missing Value Handling**: Interpolated missing historical records for continuous time-series consistency.

### C. Feature Engineering
We utilized a multi-generational feature set:
- **Temporal Features**: Day-of-week, Month, Quarter, and Year.
- **Calendar Events**: National holidays, payday windows (25th-2nd), and lunar-based events.
- **Lag/Rolling Features**: 7, 14, and 28-day lags and rolling averages to capture recent momentum.
- **Hierarchical Features**: Category and Sub-category level volume trends.

### D. Model Architecture: The Three-Phase Pipeline

#### Phase 1: Diverse ML Ensemble
The base forecasts are generated using an ensemble of Gradient Boosting Decision Trees (GBDT):
- **XGBoost**: Captures non-linear trend interactions.
- **LightGBM**: Highly efficient for large-scale SKU-level training.
- **CatBoost**: Superior handling of categorical features like SKU_ID and Category.

#### Phase 2: Top-Weight Regime Correction
We identified that global models often "smooth out" recent regime shifts in high-weight items. This phase applies surgical multipliers based on the ratio of recent 28-day demand vs. the model's baseline, capped at 1.25x for safety.

#### Phase 3: Tier-2 Growth/Decay Refinement
The final optimization layer focuses on "Tier-2" SKUs (Rank 3-80 by weight). We implemented a "Controlled Consolidation" strategy:
- **Growth Capture**: Strengthening forecasts for items where recent demand consistently outperformed historical patterns.
- **Defensive Offsets**: Deepening reductions for confirmed decay items to maintain volume neutrality and prevent over-prediction penalties.

---

## 3. Results & Performance

### Table 1: Model Evolution & Public Leaderboard Progression
| Phase | Version | Core Strategic Shift | Public Score |
| :--- | :--- | :--- | :--- |
| Baseline | v14 | Established profit-weighted ML base with regime protection. | 0.49543 |
| Refinement | v28 | Deep SKU-specific rebuild for Top 5 items. | 0.49472 |
| Optimization | v30 | Expansion of Tier-2 growth capture. | 0.49424 |
| **Final** | **v33** | **Consolidated Tier-2 growth and deep decay offsets.** | **0.49420** |

### Table 2: Component Contribution (v33)
| Component | Design Choice | Rationale |
| :--- | :--- | :--- |
| **Base Models** | XGB / LGB / Cat Ensemble | Maximize diversity and capture different variance patterns. |
| **Weighting** | Profit-Weighted Training | Directly optimize for the WRMSSE metric. |
| **Regime Layer** | Surgical Trend Multipliers | Recover recent demand signals missed by global smoothing. |
| **Safety Layer** | 85th Percentile Volume Capping | Mitigate risk of "black swan" over-prediction penalties. |

---

## 4. Ablation Study & Lessons Learned

### Table 3: Failed Strategy Analysis
| Strategy | Version | Failure Mode | Lesson Learned |
| :--- | :--- | :--- | :--- |
| Tier-1 Reduction | v26 | Severe score degradation (0.49922). | Tier-1 items (Top 2) are already optimally baseline-calibrated. |
| Cell-Level Expert | v27 | Neutral performance (0.49543). | Broad, non-surgical adjustments dilute high-confidence signals. |
| Ablation Refine | v32 | Score regression (0.49427). | Removing decay offsets lead to volume inflation and penalty. |
| Calendar Shock | v35 | Slight regression (0.49430). | High-risk rebound attempts on Tier-1 are statistically unstable. |

---

## 5. Pipeline Visual Representation

```text
Raw Transaction Data
       │
       ▼
Feature Engineering (Temporal, Lags, Calendar)
       │
       ▼
Base Ensemble (XGB + LGB + CatBoost)
       │
       ▼
[Stage 1] Profit-Weighted Multi-Model Blending
       │
       ▼
[Stage 2] Top-Weight Regime Correction (Surgical Trends)
       │
       ▼
[Stage 3] Tier-2 Growth/Decay Refinement (v33 Logic)
       │
       ▼
Final Submission Validation (Checksums & Format)
       │
       ▼
    Selected Solution (LB 0.49420)
```

## 6. Final Validation & Reproducibility
The final solution was validated for:
1.  **Volume Neutrality**: Ensuring total predicted volume aligns with historical aggregate demand.
2.  **Horizon Stability**: Comparing F1 (Days 1-28) vs F2 (Days 29-56) performance consistency.
3.  **Reproducibility**: Environment-locked dependencies and deterministic random seeds (Seed: 42).

**Final Selected Champion**: `champion_v2_33_controlled_tier2_all_in.csv`  
**Public Score**: **0.49420**
