# Unidro Data Analysis Hackathon

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![CV](https://img.shields.io/badge/CV-OpenCV%20%7C%20Ultralytics-informational.svg)]()

Data analysis and computer vision solutions for the Unidro Mining & Geological Drilling Hackathon, combining tabular borehole depth logs (`from-to-rqd.xlsx`) with automated Rock Quality Designation (RQD) assessment from core-box photographs.

## Problem & Dataset

- **Domain:** Geological drilling logs and ~1.1 m core-box photographs across multiple mines and boreholes (`Mine-Borehole-Box.jpg`).
- **Q1 (`q1_initial_exploration`):** Structured exploration and summary statistics over borehole drilling depth runs (`from-to-rqd.xlsx`) and image metadata.
- **Q2 (`q2_quality_assessment`):** Automated core-sample quality assessment and RQD computation from `train/` and `test-rqd/` core-box imagery.

## Methodology & Pipeline

- **Q1 (`q1_initial_exploration/submit.py`, `colab_submit.py`):** Loads Excel drilling logs via `pandas`/`openpyxl`, validates borehole/run alignment against core-box image files, and exports exploratory outputs.
- **Q2 (`q2_quality_assessment/colab_submit.py`):** Uses `opencv-python`, `numpy`, and `ultralytics` (YOLO) to detect/measure intact core segments in box images and estimate RQD scores.
- Both tasks include dedicated `COLAB_GUIDE.md` instructions for GPU-accelerated execution in Google Colab.

## Evaluation & Results

<!-- TODO: Add RQD prediction error metrics (MAE / RMSE) once hackathon test ground truth is available -->

## Tech Stack & Reproducibility

- **Q1:** `pandas`, `openpyxl`, `pillow`
- **Q2:** `pandas`, `openpyxl`, `opencv-python`, `numpy`, `pillow`, `ultralytics`

```bash
git clone https://github.com/AlirezasDev/unidro-data-analysis-hackathon.git
cd unidro-data-analysis-hackathon

# Q1 local run
cd q1_initial_exploration
pip install -r requirements.txt
python submit.py
```

For Q2 (GPU recommended), follow `q2_quality_assessment/COLAB_GUIDE.md` and run `q2_quality_assessment/colab_submit.py`.

## Project Structure

```text
unidro-data-analysis-hackathon/
├── q1_initial_exploration/     # Borehole depth & image metadata exploration (local + Colab)
├── q2_quality_assessment/      # OpenCV / Ultralytics RQD core-box quality assessment
└── README.md
```

## License & Contact

- **License:** See repository `LICENSE` file (if present); otherwise all rights reserved for educational/portfolio viewing.
- **Author:** [Alireza Sepehri](https://github.com/AlirezasDev) · [LinkedIn](https://www.linkedin.com/in/alsep/) · [alsep.ir](https://alsep.ir)
