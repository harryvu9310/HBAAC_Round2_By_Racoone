
import pandas as pd
import numpy as np
import os

def load_submission(path, template_ids):
    """Loads a submission file and ensures it matches the template order."""
    df = pd.read_csv(path)
    df = df.set_index('id').reindex(template_ids).reset_index()
    return df

def apply_overrides(base_df, template_ids, overrides):
    """
    Applies SKU-level multipliers to a base submission.
    
    Args:
        base_df: The baseline submission DataFrame.
        template_ids: The ordered list of IDs from sample_submission.
        overrides: Dict mapping ItemCode to multiplier (e.g. {'SKU-15599': 1.4}).
    """
    v = base_df.copy()
    ids = v['id'].values
    f_cols = [f'F{i}' for i in range(1, 29)]
    changed_rows = 0
    for sku, mult in overrides.items():
        for row_type in ['validation', 'evaluation']:
            row_id = f"{sku}_{row_type}"
            if row_id in ids:
                idx = np.where(ids == row_id)[0][0]
                # Note: In the final workflow, we often applied multipliers to 
                # a specific stable baseline (v14) to maintain consistency.
                v.iloc[idx, 1:] = base_df.iloc[idx, 1:].values.astype(float) * mult
                changed_rows += 1
    return v, changed_rows
