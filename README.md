# Unidro Data Analysis Hackathon

A comprehensive data analysis project for analyzing geological drilling data and core samples from mining sites on planet Eos.

## Project Overview

This hackathon focuses on analyzing core sample images and drilling depth data from multiple mining sites. The dataset contains:
- Core box images (approximately 1.1 meters each)
- Drilling depth information (From-To depths per Run)
- Multiple boreholes (gمانه) across different mines

## Project Structure

```
unidro-data-analysis-hackathon/
├── q1_initial_exploration/     # Initial data exploration
├── q2_core_quality_assessment/ # Core quality analysis
└── q3_advanced_analysis/       # Advanced geological analysis
```

## Data Structure

- **train/**: Training images of core boxes (format: Mine-Borehole-Box.jpg)
- **test-rqd/**: Test images for quality assessment
- **from-to-rqd.xlsx**: Drilling depth data (From, To depths per Run)

## Getting Started

1. Clone the repository
2. Download data from provided links
3. Navigate to each question directory
4. Install dependencies: `pip install -r requirements.txt`
5. Run analysis: `python submit.py`

## Author

Implemented by: Alireza Sepehri