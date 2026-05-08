## Google Colab Setup for Q2: RQD Calculation

### Step 1: Install Dependencies

```python
!pip install opencv-python pandas openpyxl pillow numpy
```

### Step 2: Mount Drive or Upload Data

**Option A: Using Google Drive**
```python
from google.colab import drive
drive.mount('/content/drive')

# Set paths
TRAIN_DIR = '/content/drive/MyDrive/unidro/train'
TEST_DIR = '/content/drive/MyDrive/unidro/test-rqd'
LABEL_FILE = '/content/drive/MyDrive/unidro/label.xlsx'
EXCEL_FILE = '/content/drive/MyDrive/unidro/from-to-rqd.xlsx'
OUTPUT_FILE = '/content/output.csv'
```

**Option B: Direct Upload**
```python
# Files should be in /content/
TRAIN_DIR = '/content/train'
TEST_DIR = '/content/test-rqd'
LABEL_FILE = '/content/label.xlsx'
EXCEL_FILE = '/content/from-to-rqd.xlsx'
OUTPUT_FILE = '/content/output.csv'
```

### Step 3: Run Analysis

Copy the code from `colab_submit.py` into a Colab cell:

```python
import os
import cv2
import pandas as pd
import numpy as np
from pathlib import Path

# Configuration
TRAIN_DIR = '/content/train'
TEST_DIR = '/content/test-rqd'
LABEL_FILE = '/content/label.xlsx'
EXCEL_FILE = '/content/from-to-rqd.xlsx'
OUTPUT_FILE = '/content/output.csv'

BOX_LENGTH_METERS = 1.1

# [Functions from colab_submit.py]
# ... paste all helper functions ...

# Run analysis
print("Processing test images...")
results_df = process_test_images()

if results_df is not None and len(results_df) > 0:
    output_df = results_df[['RunId', 'Prediction']].copy()
    output_df.to_csv(OUTPUT_FILE, index=False)
    print(f"Results saved to {OUTPUT_FILE}")
    print(output_df.head())
```

### Step 4: Download Results

```python
from google.colab import files
files.download('/content/output.csv')
```

## Algorithm Overview

1. **Parse RunId**: Extract mine, borehole, box number, and run number
2. **Get Run Length**: From `from-to-rqd.xlsx` (To - From)
3. **Get Rocks Length**: From `label.xlsx` for rocks ≥10cm
4. **Calculate RQD**: RQD% = (rocks_length / run_length) × 100
5. **Map to Group**: Convert RQD% to group (1-5)

## Output Format

CSV file with columns:
- `RunId`: Run identifier (e.g., M3-BH135-1-1)
- `Prediction`: RQD group (1-5)

Example:
```
RunId,Prediction
M3-BH135-1-1,3
M3-BH135-1-2,1
M3-BH135-1-3,5
```

## Troubleshooting

- **File not found**: Check paths and ensure files are in correct locations
- **Wrong RunIds**: Verify format is Mine-Borehole-BoxNum-RunNum
- **Zero RQD**: May happen if no rocks ≥10cm are labeled