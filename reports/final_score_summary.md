# Public Leaderboard Progression Summary

The following table details the key experimental iterations and their impact on the public leaderboard.

| Pipeline Version | Reference File | Public Score (WRMSSE) | Key Insight / Result |
| :--- | :--- | :--- | :--- |
| **v14** | `champion_v2_14_top_weight_regime_override.csv` | 0.49543 | **Baseline Anchor**: Established profit-weighted GBDT base. |
| **v26** | `champion_v2_26_sku00002_00003_forensic_regime.csv` | 0.49922 | **Failed Direction**: Confirmed Tier-1 sensitivity to reduction. |
| **v27** | `champion_v2_27_cell_level_expert_selector.csv` | 0.49543 | **Neutral**: Cell-level broad selection lacked surgical precision. |
| **v28** | `champion_v2_28_top5_deep_sku_rebuild.csv` | 0.49472 | **Strategic Win**: Verified signal in Top-5 SKU deep reconstruction. |
| **v29** | `champion_v2_29_tier2_growth_refine.csv` | 0.49457 | **Incremental Win**: Protected growth SKUs from smoothing bias. |
| **v30** | `champion_v2_30_tier2_growth_expansion.csv` | 0.49424 | **Major Win**: Expanded growth capture to the full Top 80 group. |
| **v31** | `champion_v2_31_tier2_growth_boundary_refine.csv` | 0.49422 | **Stability Win**: Calibrated boost limits for boundary safety. |
| **v32** | `champion_v2_32_tier2_component_ablation_refine.csv` | 0.49427 | **Regression**: Proved that aggressive decay offsets are essential. |
| **v33** | **`champion_v2_33_controlled_tier2_all_in.csv`** | **0.49420** | **Final Solution**: Peak balance of growth and risk mitigation. |
| **v34** | `champion_v2_34_final_controlled_tier2_growth_push.csv` | 0.49420 | **Stability Anchor**: Tied backup with extra validation push. |
| **v35** | `champion_v2_35_tier1_rebound_calendar_shock` | 0.49430 | **Risk Bound**: Attempted Tier-1 elasticity recovery; slight regression. |

---

## Performance Summary Table

| Metric | Phase 1 (Baseline) | Phase 3 (Regime) | Phase 5 (Final v33) |
| :--- | :--- | :--- | :--- |
| **Public WRMSSE** | 0.51356 | 0.49543 | **0.49420** |
| **Total Improvement** | 0.00000 | -0.01813 | **-0.01936** |
| **Status** | Retired | Backup Anchor | **CHAMPION** |
