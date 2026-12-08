# Student Performance Analysis

A reproducible data-science project using the UCI Student Performance dataset for Portuguese secondary-school students.

## Overview

The project explores final grade patterns and trains a baseline classifier to estimate whether a student will pass. Pass is defined as `G3 >= 10`. Earlier grades `G1` and `G2` are excluded to prevent near-direct grade leakage.

## Questions

- How are final grades distributed?
- How do study time, absences, and selected background variables relate to final grades?
- Can a baseline model identify likely pass/fail outcomes using non-grade attributes?

## Method

1. Download the UCI ZIP archive.
2. Load `student-mat.csv` with semicolon separators.
3. Inspect data types and missing values.
4. Create the binary pass/fail target from `G3`.
5. Explore grade distributions and numeric correlations.
6. Split numeric and categorical features.
7. Apply median/mode imputation, scaling, and one-hot encoding.
8. Train class-balanced logistic regression on a stratified hold-out split.
9. Generate a confusion matrix and classification report.

## Results

Representative hold-out results:

| Metric | Score |
| --- | ---: |
| Accuracy | 59.6% |
| Precision | 70.3% |
| Recall | 68.2% |
| F1 | 69.2% |

## Outputs

The script writes the following files to `outputs/`:

- `final_grade_distribution.png`
- `grade_by_study_time.png`
- `numeric_correlation_heatmap.png`
- `confusion_matrix.png`
- `classification_report.txt`

## Setup and run

Python 3.10 or newer is recommended.

```powershell
cd data-projects/student-performance-analysis
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python analyze.py
```

## Project structure

```text
student-performance-analysis/
|-- analyze.py
|-- requirements.txt
|-- README.md
`-- outputs/
```

## Dataset

- [UCI Student Performance dataset](https://archive.ics.uci.edu/dataset/320/student+performance)
- Source: UCI Machine Learning Repository
- Target: pass/fail derived from the final grade `G3`

## Technologies

- Python
- pandas and NumPy
- Matplotlib and seaborn
- scikit-learn

## Limitations

The dataset is small and reflects a particular educational context. Results are exploratory and not causal. The model must not be used for consequential decisions about real students. Fairness review, external validation, and repeated cross-validation would be needed before broader use.

## Possible improvements

- Compare several classifiers.
- Use cross-validation and confidence intervals.
- Tune the pass/fail threshold.
- Evaluate performance across demographic subgroups.
- Test whether the model generalizes to another school or academic period.