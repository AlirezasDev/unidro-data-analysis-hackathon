# Question 2: Core Quality Assessment (RQD Calculation)

This project analyzes core sample images to detect rocks and wood, then calculates the Rock Quality Designation (RQD) for each drilling run.

## Problem

Calculate RQD (Rock Quality Designation) for core samples:
- Detect rocks ≥10cm and wood in core box images
- Use label.xlsx for training data
- Calculate RQD for each run: RQD = (Σ rock length ≥10cm / total run length) × 100%
- Convert RQD percentage to RQD group (1-5)
- Output: CSV with RunId and RQD group predictions

## Solution

- Parse label.xlsx to extract object labels and bounding boxes
- For each test run:
  1. Read image from test-rqd directory
  2. Get total rocks length from labels (≥10cm)
  3. Get run length from from-to-rqd.xlsx
  4. Calculate RQD percentage
  5. Convert to RQD group (1-5)
- Output: CSV with RunId and Prediction columns

## RQD Groups

| RQD Range | Group | Description |
|-----------|-------|-------------|
| [0, 25] | 1 | Heavily fractured rock |
| [25, 50) | 2 | Fractured rock |
| [50, 75) | 3 | Moderately weathered rock |
| [75, 90) | 4 | Strong rock |
| [90, 100] | 5 | Intact rock (no weathering) |

## Data Format

- **Images**: Core box images (Mine-Borehole-BoxNum.jpg)
- **label.xlsx**: Contains object labels with bounding boxes
- **from-to-rqd.xlsx**: Contains RunId with From and To depths

## Implementation

Uses pandas for data processing, OpenCV for image analysis.

## Files

- `colab_submit.py`: Main analysis script for Google Colab
- `COLAB_GUIDE.md`: Step-by-step instructions