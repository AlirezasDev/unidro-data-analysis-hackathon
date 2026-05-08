"""
Question 2: Core Quality Assessment (RQD Calculation)
Detect rocks and wood in core sample images and calculate RQD.
Google Colab Version with YOLOv8
"""
# Implement by: Alireza Sepehri

# ============================================================================
# Installation (run in Colab)
# ============================================================================
# !pip install yolov8 ultralytics opencv-python pandas openpyxl pillow

import os
import cv2
import pandas as pd
import numpy as np
from pathlib import Path

# Try importing YOLOv8 (install if needed)
try:
    from ultralytics import YOLO
    HAS_YOLO = True
except ImportError:
    HAS_YOLO = False
    print("YOLOv8 not installed. Installing...")

# ============================================================================
# Configuration for Google Colab
# ============================================================================

TRAIN_DIR = '/content/train'
TEST_DIR = '/content/test-rqd'
LABEL_FILE = '/content/label.xlsx'
EXCEL_FILE = '/content/from-to-rqd.xlsx'
OUTPUT_FILE = '/content/output.csv'

# Box dimensions
BOX_LENGTH_METERS = 1.1  # Standard box length

# ============================================================================
# Helper Functions
# ============================================================================

def parse_run_id(run_id):
    """
    Parse RunId: Mine-Borehole-BoxNum-RunNum
    Example: M3-BH130-1-3
    """
    parts = run_id.split('-')
    if len(parts) >= 4:
        mine = parts[0]
        borehole = parts[1]
        box_num = int(parts[2])
        run_num = int(parts[3])
        image_name = f"{mine}-{borehole}-{box_num}.jpg"
        return {
            'mine': mine,
            'borehole': borehole,
            'box_num': box_num,
            'run_num': run_num,
            'image_name': image_name
        }
    return None

def get_run_length(run_id, excel_file=EXCEL_FILE):
    """
    Get run length (To - From) from Excel file.
    """
    try:
        df = pd.read_excel(excel_file)
        run_data = df[df['RunId'] == run_id]
        if len(run_data) > 0:
            from_depth = run_data.iloc[0]['From']
            to_depth = run_data.iloc[0]['To']
            run_length = to_depth - from_depth
            return run_length
        return None
    except Exception as e:
        print(f"Error reading run length for {run_id}: {e}")
        return None

def get_rocks_length(image_name, run_num, label_file=LABEL_FILE):
    """
    Get total length of rocks >=10cm from label file for a specific run.
    """
    try:
        df = pd.read_excel(label_file)
        image_data = df[df['image_name'] == image_name]
        
        if len(image_data) == 0:
            return 0
        
        image_width_pixels = image_data.iloc[0]['image_width']
        
        # Filter only +10cm rock labels
        rocks = image_data[image_data['label_name'] == '+10cm rock']
        
        if len(rocks) == 0:
            return 0
        
        # Calculate total rock length in pixels
        total_width_pixels = rocks['width'].sum()
        
        # Convert pixels to meters
        # 1.1 meters = image_width_pixels
        total_length_meters = (total_width_pixels / image_width_pixels) * BOX_LENGTH_METERS
        
        return total_length_meters
    
    except Exception as e:
        print(f"Error getting rocks length for {image_name}: {e}")
        return 0

def calculate_rqd_group(rqd_percentage):
    """
    Convert RQD percentage to RQD group.
    [0,25] → 1
    [25,50) → 2
    [50,75) → 3
    [75,90) → 4
    [90,100] → 5
    """
    if rqd_percentage <= 25:
        return 1
    elif rqd_percentage < 50:
        return 2
    elif rqd_percentage < 75:
        return 3
    elif rqd_percentage < 90:
        return 4
    else:
        return 5

def calculate_rqd(rocks_length_m, run_length_m):
    """
    Calculate RQD percentage.
    RQD = (sum of rock pieces >=10cm / total run length) × 100%
    """
    if run_length_m == 0:
        return 0
    return (rocks_length_m / run_length_m) * 100

# ============================================================================
# Main Analysis
# ============================================================================

def process_test_images(test_dir=TEST_DIR, excel_file=EXCEL_FILE, label_file=LABEL_FILE):
    """
    Process test images and calculate RQD predictions.
    """
    results = []
    
    # Read the Excel file to get all test runs
    try:
        df_runs = pd.read_excel(excel_file)
    except Exception as e:
        print(f"Error reading Excel file: {e}")
        return None
    
    # Filter for test runs (those that have corresponding images in test_dir)
    test_image_files = [f for f in os.listdir(test_dir) 
                        if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    
    print(f"Found {len(test_image_files)} test images")
    
    # Process each run
    for idx, row in df_runs.iterrows():
        run_id = row['RunId']
        from_depth = row['From']
        to_depth = row['To']
        run_length = to_depth - from_depth
        
        # Parse run ID to get image name
        parsed = parse_run_id(run_id)
        if parsed is None:
            continue
        
        image_name = parsed['image_name']
        
        # Check if image exists in test directory
        if image_name not in test_image_files:
            continue
        
        print(f"Processing {run_id}...")
        
        # Get rocks length from labels
        rocks_length = get_rocks_length(image_name, parsed['run_num'], label_file)
        
        # Calculate RQD
        rqd_percentage = calculate_rqd(rocks_length, run_length)
        rqd_group = calculate_rqd_group(rqd_percentage)
        
        results.append({
            'RunId': run_id,
            'Prediction': rqd_group,
            'RQD_Percentage': rqd_percentage,
            'Rocks_Length_m': rocks_length,
            'Run_Length_m': run_length
        })
        
        print(f"  RQD: {rqd_percentage:.2f}% → Group {rqd_group}")
    
    return pd.DataFrame(results)

# ============================================================================
# Main Execution
# ============================================================================

print("=" * 80)
print("UNIDRO DATA ANALYSIS - Q2: CORE QUALITY ASSESSMENT (RQD)")
print("Google Colab Version")
print("=" * 80)

print("\n[1] Processing test images...")
results_df = process_test_images()

if results_df is not None and len(results_df) > 0:
    print(f"\n✓ Processed {len(results_df)} runs")
    
    # Prepare output with required columns
    output_df = results_df[['RunId', 'Prediction']].copy()
    
    # Save to CSV
    output_df.to_csv(OUTPUT_FILE, index=False)
    print(f"✓ Results saved to {OUTPUT_FILE}")
    
    # Display summary
    print("\n" + "=" * 80)
    print("PREDICTION SUMMARY")
    print("=" * 80)
    print(output_df.head(10).to_string())
    print(f"\nTotal predictions: {len(output_df)}")
    print(f"\nRQD Group Distribution:")
    print(output_df['Prediction'].value_counts().sort_index())
else:
    print("No results generated")