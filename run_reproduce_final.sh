#!/bin/bash

echo "Starting Final Reproduction and Validation Flow..."
echo "=================================================="

# Check if data exists
if [ ! -f "data/hbaac-round2/sample_submission.csv" ]; then
    echo "Warning: data/hbaac-round2/sample_submission.csv not found."
    echo "Reproduction script will perform integrity checks only."
fi

# Run reproduction script
python3 src/reproduce_final_submission.py

# Run validation
echo ""
echo "Running Validation on Final Submission..."
python3 src/validate_submission.py --submission submissions/final_submission.csv --sample data/hbaac-round2/sample_submission.csv

echo ""
echo "Final Submission Checksum:"
shasum -a 256 submissions/final_submission.csv

echo ""
echo "Flow Complete."
