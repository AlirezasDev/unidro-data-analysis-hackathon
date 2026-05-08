"""
Question 1: Initial Exploration - Google Colab Version
Analyze core sample images and drilling depth data.
Assumes data is already uploaded to Colab in /content/
"""
# Implement by: Alireza Sepehri

import os
import pandas as pd
from pathlib import Path

# ============================================================================
# Configuration for Google Colab
# ============================================================================

# Assuming data structure in Colab:
# /content/train/          - Training images
# /content/test-rqd/       - Test images
# /content/from-to-rqd.xlsx - Drilling depth data

# Modify these paths based on your actual Colab directory structure
TRAIN_DIR = '/content/train'
TEST_DIR = '/content/test-rqd'
EXCEL_FILE = '/content/from-to-rqd.xlsx'

# Alternative paths if using Google Drive
# TRAIN_DIR = '/content/drive/MyDrive/unidro/train'
# TEST_DIR = '/content/drive/MyDrive/unidro/test-rqd'
# EXCEL_FILE = '/content/drive/MyDrive/unidro/from-to-rqd.xlsx'

# ============================================================================
# Analysis Functions
# ============================================================================

def count_images(train_dir=TRAIN_DIR):
    """
    Count the number of images in the training directory.
    Images are named as: Mine-Borehole-Box.jpg
    """
    if not os.path.exists(train_dir):
        print(f"Warning: {train_dir} directory not found")
        print(f"Current directory: {os.getcwd()}")
        print(f"Available directories: {os.listdir('/content')[:10]}")
        return -1
    
    image_files = [f for f in os.listdir(train_dir) 
                   if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    return len(image_files)

def count_unique_boreholes(excel_file=EXCEL_FILE):
    """
    Count unique boreholes (گمانه) in the from-to-rqd.xlsx file.
    """
    if not os.path.exists(excel_file):
        print(f"Warning: {excel_file} not found")
        print(f"Files in /content: {os.listdir('/content')[:10]}")
        return -1
    
    try:
        # Read the Excel file
        df = pd.read_excel(excel_file)
        
        print(f"Excel shape: {df.shape}")
        print(f"Excel columns: {df.columns.tolist()}")
        
        # Try to find borehole column
        borehole_col = None
        for col_name in df.columns:
            if 'borehole' in col_name.lower() or 'bh' in col_name.lower():
                borehole_col = col_name
                break
        
        if borehole_col is None:
            # If no borehole column found, try common patterns
            for col_name in df.columns:
                if col_name.lower() in ['id', 'hole', 'well', 'site']:
                    borehole_col = col_name
                    break
        
        if borehole_col is None:
            borehole_col = df.columns[0]
            print(f"Using first column '{borehole_col}' as borehole identifier")
        
        # Count unique boreholes
        unique_boreholes = df[borehole_col].nunique()
        return unique_boreholes
    
    except Exception as e:
        print(f"Error reading Excel file: {e}")
        return -1

def get_longest_run(excel_file=EXCEL_FILE):
    """
    Find the length of the longest Run in from-to-rqd.xlsx.
    Run length = To - From (assuming these columns exist).
    """
    if not os.path.exists(excel_file):
        print(f"Warning: {excel_file} not found")
        return -1
    
    try:
        df = pd.read_excel(excel_file)
        
        # Find From and To columns
        from_col = None
        to_col = None
        
        for col_name in df.columns:
            col_lower = col_name.lower()
            if col_lower in ['from', 'depth_from', 'start', 'from_m', 'depth from']:
                from_col = col_name
            if col_lower in ['to', 'depth_to', 'end', 'to_m', 'depth to']:
                to_col = col_name
        
        if from_col is None or to_col is None:
            print(f"Could not find From/To columns")
            print(f"Available columns: {df.columns.tolist()}")
            return -1
        
        print(f"Using columns: From='{from_col}', To='{to_col}'")
        
        # Calculate run lengths
        df['run_length'] = df[to_col] - df[from_col]
        
        # Get the maximum run length (integer part only)
        max_run_length = int(df['run_length'].max())
        return max_run_length
    
    except Exception as e:
        print(f"Error calculating run length: {e}")
        return -1

def get_max_depth_borehole(excel_file=EXCEL_FILE):
    """
    Find the borehole with the maximum To depth.
    Return format: "Mine-Borehole"
    """
    if not os.path.exists(excel_file):
        print(f"Warning: {excel_file} not found")
        return "-1"
    
    try:
        df = pd.read_excel(excel_file)
        
        # Find To column and borehole column
        to_col = None
        borehole_col = None
        
        for col_name in df.columns:
            col_lower = col_name.lower()
            if col_lower in ['to', 'depth_to', 'end', 'to_m', 'depth to']:
                to_col = col_name
            if 'borehole' in col_lower or 'bh' in col_lower:
                borehole_col = col_name
        
        if to_col is None or borehole_col is None:
            print(f"Could not find To or Borehole columns")
            return "-1"
        
        # Find row with maximum To depth
        max_idx = df[to_col].idxmax()
        max_depth_borehole = df.loc[max_idx, borehole_col]
        
        return str(max_depth_borehole)
    
    except Exception as e:
        print(f"Error finding max depth borehole: {e}")
        return "-1"

# ============================================================================
# Main Analysis
# ============================================================================

print("=" * 80)
print("UNIDRO DATA ANALYSIS - Q1: INITIAL EXPLORATION")
print("Google Colab Version")
print("=" * 80)

# Question 1: Count images
print("\n[Q1] Counting images in train directory...")
print(f"Looking in: {TRAIN_DIR}")
num_images = count_images(TRAIN_DIR)
print(f"✓ Number of images: {num_images}")

# Question 2: Count boreholes
print("\n[Q2] Counting unique boreholes...")
print(f"Reading from: {EXCEL_FILE}")
num_boreholes = count_unique_boreholes(EXCEL_FILE)
print(f"✓ Number of boreholes: {num_boreholes}")

# Question 3: Get longest run
print("\n[Q3] Finding longest run...")
longest_run = get_longest_run(EXCEL_FILE)
print(f"✓ Longest run length: {longest_run}")

# Question 4: Get borehole with max depth
print("\n[Q4] Finding borehole with maximum depth...")
max_depth_borehole = get_max_depth_borehole(EXCEL_FILE)
print(f"✓ Borehole with max depth: {max_depth_borehole}")

# Prepare output
output_lines = [
    str(num_images),
    str(num_boreholes),
    str(longest_run),
    str(max_depth_borehole)
]

# Write output to Colab
output_file = '/content/output.txt'
with open(output_file, 'w') as f:
    f.write('\n'.join(output_lines))

print("\n" + "=" * 80)
print("RESULTS SUMMARY")
print("=" * 80)
for i, line in enumerate(output_lines, 1):
    print(f"Q{i}: {line}")

print(f"\n✓ Output saved to: {output_file}")
print("=" * 80)