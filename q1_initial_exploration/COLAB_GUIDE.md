## Google Colab Setup and Execution Guide

### Step 1: Upload Data to Colab

```python
# If data is in Google Drive, mount it first:
from google.colab import drive
drive.mount('/content/drive')

# Then set paths to your data:
# TRAIN_DIR = '/content/drive/MyDrive/unidro-data/train'
# EXCEL_FILE = '/content/drive/MyDrive/unidro-data/from-to-rqd.xlsx'
```

Or if you uploaded to Colab directly:
```python
# Files should be in /content/
# Structure: /content/train/, /content/test-rqd/, /content/from-to-rqd.xlsx
```

### Step 2: Run Analysis

Copy and paste the following code into a Colab cell:

```python
import os
import pandas as pd
from pathlib import Path

# ============================================================================
# Configuration
# ============================================================================

TRAIN_DIR = '/content/train'
EXCEL_FILE = '/content/from-to-rqd.xlsx'

# ============================================================================
# Analysis Functions
# ============================================================================

def count_images(train_dir):
    if not os.path.exists(train_dir):
        print(f"Warning: {train_dir} not found")
        return -1
    image_files = [f for f in os.listdir(train_dir) 
                   if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    return len(image_files)

def count_unique_boreholes(excel_file):
    if not os.path.exists(excel_file):
        return -1
    try:
        df = pd.read_excel(excel_file)
        borehole_col = df.columns[0]  # Adjust if needed
        for col_name in df.columns:
            if 'borehole' in col_name.lower() or 'bh' in col_name.lower():
                borehole_col = col_name
                break
        return df[borehole_col].nunique()
    except:
        return -1

def get_longest_run(excel_file):
    if not os.path.exists(excel_file):
        return -1
    try:
        df = pd.read_excel(excel_file)
        from_col = None
        to_col = None
        for col_name in df.columns:
            if col_name.lower() in ['from', 'depth_from', 'start']:
                from_col = col_name
            if col_name.lower() in ['to', 'depth_to', 'end']:
                to_col = col_name
        if from_col and to_col:
            df['run_length'] = df[to_col] - df[from_col]
            return int(df['run_length'].max())
        return -1
    except:
        return -1

def get_max_depth_borehole(excel_file):
    if not os.path.exists(excel_file):
        return "-1"
    try:
        df = pd.read_excel(excel_file)
        to_col = None
        borehole_col = df.columns[0]
        for col_name in df.columns:
            if col_name.lower() in ['to', 'depth_to', 'end']:
                to_col = col_name
            if 'borehole' in col_name.lower() or 'bh' in col_name.lower():
                borehole_col = col_name
        if to_col:
            max_idx = df[to_col].idxmax()
            return str(df.loc[max_idx, borehole_col])
        return "-1"
    except:
        return "-1"

# ============================================================================
# Run Analysis
# ============================================================================

print("Starting Q1 Analysis...")

num_images = count_images(TRAIN_DIR)
print(f"Q1: {num_images}")

num_boreholes = count_unique_boreholes(EXCEL_FILE)
print(f"Q2: {num_boreholes}")

longest_run = get_longest_run(EXCEL_FILE)
print(f"Q3: {longest_run}")

max_depth_borehole = get_max_depth_borehole(EXCEL_FILE)
print(f"Q4: {max_depth_borehole}")

# Save output
output_lines = [
    str(num_images),
    str(num_boreholes),
    str(longest_run),
    str(max_depth_borehole)
]

with open('/content/output.txt', 'w') as f:
    f.write('\n'.join(output_lines))

print("\nResults saved to /content/output.txt")
```

### Step 3: Download Results

```python
from google.colab import files
files.download('/content/output.txt')
```

### Troubleshooting

If paths don't work, check available files:
```python
import os
print(os.listdir('/content'))
```

Adjust `TRAIN_DIR` and `EXCEL_FILE` paths based on actual file locations.