"""
Question 1: Initial Exploration
Analyze core sample images and drilling depth data.
"""
# Implement by: Alireza Sepehri

import os
import pandas as pd
from pathlib import Path

def count_images(train_dir='train'):
    """
    Count the number of images in the training directory.
    Images are named as: Mine-Borehole-Box.jpg
    """
    if not os.path.exists(train_dir):
        print(f"Warning: {train_dir} directory not found")
        return -1
    
    image_files = [f for f in os.listdir(train_dir) 
                   if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    return len(image_files)

def count_unique_boreholes(excel_file='from-to-rqd.xlsx'):
    """
    Count unique boreholes (gمانه) in the from-to-rqd.xlsx file.
    Boreholes are typically in a column (usually named something like 'Borehole' or 'ID').
    """
    if not os.path.exists(excel_file):
        print(f"Warning: {excel_file} not found")
        return -1
    
    try:
        # Read the Excel file
        df = pd.read_excel(excel_file)
        
        # Print column names for debugging
        print(f"Excel columns: {df.columns.tolist()}")
        
        # Try to find borehole column (common names: Borehole, BH, ID, Hole, etc.)
        borehole_col = None
        for col_name in df.columns:
            if 'borehole' in col_name.lower() or 'bh' in col_name.lower() or col_name.lower() == 'id':
                borehole_col = col_name
                break
        
        if borehole_col is None:
            # If no borehole column found, try the first column
            borehole_col = df.columns[0]
            print(f"Using column '{borehole_col}' as borehole identifier")
        
        # Count unique boreholes
        unique_boreholes = df[borehole_col].nunique()
        return unique_boreholes
    
    except Exception as e:
        print(f"Error reading Excel file: {e}")
        return -1

def get_longest_run(excel_file='from-to-rqd.xlsx'):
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
            if col_name.lower() in ['from', 'depth_from', 'start']:
                from_col = col_name
            if col_name.lower() in ['to', 'depth_to', 'end']:
                to_col = col_name
        
        if from_col is None or to_col is None:
            print(f"Could not find From/To columns. Available: {df.columns.tolist()}")
            return -1
        
        # Calculate run lengths
        df['run_length'] = df[to_col] - df[from_col]
        
        # Get the maximum run length (integer part only)
        max_run_length = int(df['run_length'].max())
        return max_run_length
    
    except Exception as e:
        print(f"Error calculating run length: {e}")
        return -1

def get_max_depth_borehole(excel_file='from-to-rqd.xlsx'):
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
            if col_name.lower() in ['to', 'depth_to', 'end']:
                to_col = col_name
            if 'borehole' in col_name.lower() or 'bh' in col_name.lower() or col_name.lower() == 'id':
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

def main():
    """Main analysis function."""
    print("Starting initial exploration...")
    
    # Question 1: Count images
    print("\nQ1: Counting images in train directory...")
    num_images = count_images('train')
    print(f"Number of images: {num_images}")
    
    # Question 2: Count boreholes
    print("\nQ2: Counting unique boreholes...")
    num_boreholes = count_unique_boreholes('from-to-rqd.xlsx')
    print(f"Number of boreholes: {num_boreholes}")
    
    # Question 3: Get longest run
    print("\nQ3: Finding longest run...")
    longest_run = get_longest_run('from-to-rqd.xlsx')
    print(f"Longest run length: {longest_run}")
    
    # Question 4: Get borehole with max depth
    print("\nQ4: Finding borehole with maximum depth...")
    max_depth_borehole = get_max_depth_borehole('from-to-rqd.xlsx')
    print(f"Borehole with max depth: {max_depth_borehole}")
    
    # Write output
    output_lines = [
        str(num_images),
        str(num_boreholes),
        str(longest_run),
        str(max_depth_borehole)
    ]
    
    with open('output.txt', 'w') as f:
        f.write('\n'.join(output_lines))
    
    print("\noutput.txt generated successfully!")
    print("\n=== RESULTS ===")
    for i, line in enumerate(output_lines, 1):
        print(f"Q{i}: {line}")

if __name__ == "__main__":
    main()