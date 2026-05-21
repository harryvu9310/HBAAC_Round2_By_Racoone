import pandas as pd
import numpy as np
import sys
import argparse

def validate_submission(sub_path, sample_sub_path):
    print(f"Validating {sub_path} against {sample_sub_path}...")
    
    try:
        sub = pd.read_csv(sub_path)
    except Exception as e:
        print(f"Error loading submission: {e}")
        return False
        
    try:
        sample = pd.read_csv(sample_sub_path)
    except Exception as e:
        print(f"Error loading sample submission: {e}. Please ensure data is in the expected path.")
        return False
    
    errors = []
    
    # 1. Shape check
    if sub.shape != sample.shape:
        errors.append(f"Shape mismatch: {sub.shape} vs {sample.shape}")
    
    # 2. Columns check
    if list(sub.columns) != list(sample.columns):
        errors.append(f"Column mismatch: {list(sub.columns)} vs {list(sample.columns)}")
        
    # 3. ID order check
    if not (sub['id'] == sample['id']).all():
        errors.append("ID order mismatch or incorrect IDs")
        
    # 4. NaN / Inf check
    if sub.isnull().values.any():
        errors.append("NaN values found in submission")
    if np.isinf(sub.iloc[:, 1:].values).any():
        errors.append("Inf values found in submission")
        
    # 5. Negative values check
    if (sub.iloc[:, 1:].values < 0).any():
        errors.append("Negative values found in submission")

    # 6. Duplicated ID check
    if sub['id'].duplicated().any():
        errors.append("Duplicated IDs found")

    if errors:
        print("Validation FAILED:")
        for err in errors:
            print(f"  - {err}")
        return False
    else:
        print("Validation PASSED")
        
        # Summary statistics
        pred_values = sub.iloc[:, 1:].values
        total_volume = np.sum(pred_values)
        nonzero_cells = np.count_nonzero(pred_values)
        max_pred = np.max(pred_values)
        total_cells = pred_values.size
        
        print("\nSubmission Summary:")
        print(f"  - Total Prediction Volume: {total_volume:.2f}")
        print(f"  - Non-zero Cells: {nonzero_cells} ({nonzero_cells/total_cells:.2%})")
        print(f"  - Max Prediction: {max_pred:.2f}")
        print(f"  - Total Rows: {len(sub)}")
        print(f"  - Unique SKUs: {len(sub)//2}")
        
        return True

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Validate HABC submission file.')
    parser.add_argument('--submission', type=str, required=True, help='Path to submission CSV')
    parser.add_argument('--sample', type=str, required=True, help='Path to sample_submission CSV')
    
    args = parser.parse_args()
    
    if validate_submission(args.submission, args.sample):
        sys.exit(0)
    else:
        sys.exit(1)
