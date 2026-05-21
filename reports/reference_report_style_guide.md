# Reference Report Style Guide

This guide is derived from the analysis of `Report_Team_Datasploit.pdf` to improve the professionalism and clarity of HBAAC solution documentation.

## 1. Report Structure & Section Ordering

- **Title & Metadata**: Include Team Name, Date, and Contact/GitHub info prominently.
- **Abstract**: 150-200 words covering: Problem context, Core Methodology, Key Results (Metrics), and Business Implications.
- **Section 1: Introduction**: Define the business context and the "Big Idea" of the solution.
- **Section 2: EDA & Strategic Insights**: Organize EDA around business themes (e.g., "High-Weight SKU Leakage"). Use the **Descriptive-Diagnostic-Predictive-Prescriptive** logic.
- **Section 3: Methodology (Modeling)**:
    - **Problem Framing**: Explicitly state target variables, horizon, and constraints.
    - **Preprocessing**: Detail data cleaning and normalization.
    - **Feature Engineering**: Group features by type (e.g., Temporal, Categorical, Target-based).
    - **Architecture**: Clear description of base models, ensemble strategy, and any post-processing.
- **Section 4: Results & Validation**: Metrics table, Leaderboard vs. Local performance, and Feature Importance.
- **Appendices**: Move technical checklists, formulas, and deep-dive tables to the appendix to keep the main report readable.

## 2. Writing Tone & Vocabulary

- **Formalize Terminology**:
    - Replace "unicorn/gamble" with "high-risk exploratory candidate".
    - Replace "shot/last bullet" with "controlled final candidate".
    - Replace "messy" with "failure-driven refinement" or "ablation study".
- **Action-Oriented**: Use verbs like "capture", "mitigate", "optimize", "forecast", "recover".
- **Evidence-Based**: Every claim should be backed by a metric or a diagnostic finding.

## 3. Model Section Introduction Pattern

- Start with a "Pipeline Overview" (e.g., "Pipeline V33").
- State the design choice vs. the business purpose in a table.
- Highlight the "Metric-Aware" nature of the strategy (e.g., "Profit-weighted training to align with WRMSSE").

## 4. Table Formatting Style

- **Clear Headers**: Every table must have a number and a descriptive title (e.g., "Table 1: Model Evolution").
- **Component-based**: For complex pipelines, use columns: [Component | Design Choice | Rationale/Purpose].
- **Metric Tables**: Include multiple metrics (MAE, RMSE, SMAPE) for a holistic view, even if only one is the primary leaderboard metric.

## 5. Figure/Diagram Suggestions (Markdown Text)

- Use Flowcharts for the pipeline.
- Use Hierarchy Diagrams for the ensemble structure.
- Use Comparison Diagrams for "Before vs. After" regime corrections.

## 6. Model Selection Justification

- Justify the final model based on:
    - Local Validation Stability (Mean_F2).
    - Ensemble Diversity.
    - Risk/Safety checks (Volume capping).
    - Expected improvement over noise level (> 0.0002).
