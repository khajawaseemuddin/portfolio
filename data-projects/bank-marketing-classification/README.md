# Bank Marketing Classification

A leakage-aware classification project using the UCI Bank Marketing dataset to estimate whether a client subscribed to a term deposit.

## Overview

The project demonstrates preprocessing mixed data types, class imbalance, and binary classification. The target `y` is **yes** when a client subscribed and **no** otherwise.

## Workflow

1. Download `bank-full.csv` from the UCI archive.
2. Inspect class balance and missing values.
3. Exclude `duration`, which is known only after a call and would leak post-contact information.
4. Separate numeric and categorical features.
5. Apply median/mode imputation.
6. Scale numeric columns and one-hot encode categorical columns.
7. Train class-weighted logistic regression.
8. Evaluate a stratified hold-out test set with precision, recall, F1, ROC-AUC, and a confusion matrix.

## Results

Representative hold-out metrics:

| Metric | Score |
| --- | ---: |
| Accuracy | 75.2% |
| Precision | 26.6% |
| Recall | 63.9% |
| F1 | 37.6% |
| ROC-AUC | 77.3% |

Accuracy alone is not sufficient because the positive class is a minority. The class-weighted baseline prioritizes recall for the “yes” class.

## Leakage control

The `duration` column was removed deliberately. It records call duration and is available only after a campaign interaction, so it would make a pre-call model look artificially accurate.

## Outputs

The script creates:

- `target_class_balance.png`
- `confusion_matrix.png`
- `classification_report.txt`

## Setup and run

Python 3.10 or newer is recommended.

```powershell
cd data-projects/bank-marketing-classification
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python train.py
```

## Project structure

```text
bank-marketing-classification/
|-- train.py
|-- requirements.txt
|-- README.md
`-- outputs/
```

## Dataset

- [UCI Bank Marketing Dataset](https://archive.ics.uci.edu/dataset/222/bank+marketing)
- Source: UCI Machine Learning Repository
- Target: client subscription to a term deposit

## Technologies

- Python
- pandas
- Matplotlib and seaborn
- scikit-learn

## Responsible use

This is an educational exercise using historical campaign data from one Portuguese bank. It does not establish causality and must not be used for real customer eligibility, credit, or employment decisions.

Operational use would require temporal validation, fairness review, cost-sensitive threshold selection, and external testing.

## Possible improvements

- Compare several classifiers.
- Select thresholds from precision-recall curves.
- Perform repeated cross-validation.
- Add calibration and per-group performance checks.
- Test the model by campaign period.