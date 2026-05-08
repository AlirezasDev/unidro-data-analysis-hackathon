# Question 1: Initial Exploration

This project performs an initial exploration of the geological drilling data.

## Problem

Analyze the training dataset and answer 4 key questions:
1. How many core box images are in the train directory?
2. How many unique boreholes (gمانه) are in the drilling depth data?
3. What is the length of the longest drilling Run?
4. Which borehole has the maximum drilling depth (To value)?

## Solution

- Count image files in the train directory (format: Mine-Borehole-Box.jpg)
- Parse the from-to-rqd.xlsx file
- Analyze drilling depth data (From and To columns)
- Calculate Run lengths and identify extremes
- Output: 4-line text file with answers

## Implementation

Uses pandas to read Excel files, PIL for image validation, and os for file operations.

## Data Format

- **Images**: Named as "Mine-Borehole-Box.jpg" (e.g., M3-BH130-1.jpg)
- **Excel file**: Contains From (start depth) and To (end depth) for each drilling Run

## Output

`output.txt` with 4 lines:
- Line 1: Number of images
- Line 2: Number of unique boreholes
- Line 3: Length of longest Run (integer part)
- Line 4: Borehole with maximum depth (format: Mine-Borehole)