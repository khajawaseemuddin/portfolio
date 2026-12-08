# Bike Sharing Demand Analysis

A time-aware exploratory-analysis and regression project using the UCI Bike Sharing hourly dataset.

## Project overview

The project explores how hourly bike-rental demand changes across time and weather conditions, then evaluates a Random Forest baseline on the latest 20% of observations.

## Research questions

- How does average demand vary by hour and weekday?
- Which calendar, weather, and seasonal variables are associated with rentals?
- How accurately can a model estimate hourly rentals on a chronological hold-out period?

## Method

1. Download and load the hourly UCI dataset.
2. Convert the date column and sort observations chronologically.
3. Derive year, month, day-of-week, and weekend features.
4. Visualize hourly and weekday demand patterns.
5. Exclude `casual` and `registered` because they sum directly to the target `cnt` and would create target leakage.
6. Use the oldest 80% of rows for training and the latest 20% for testing.
7. Train a 300-tree Random Forest regressor.
8. Report MAE, RMSE, R², and feature importance.

## Results

Representative chronological hold-out results:

| Metric | Result |
| --- | ---: |
| MAE | 44.70 rentals |
| RMSE | 69.17 rentals |
| R² | 0.902 |

The model is a useful baseline for this historical dataset, but it is not a substitute for live operational forecasting.

## Visual and data outputs

The script creates:

- `average_rentals_by_hour.png`
- `average_rentals_by_weekday.png`
- `feature_importance.png`
- `test_predictions.csv`
- `metrics.csv`
- `outputs/` contains only generated, reproducible files

## Repository structure

```text
bike-sharing-demand/
|-- analyze.py
|-- requirements.txt
|-- README.md
`-- outputs/
    |-- charts
    |-- test_predictions.csv
    `-- metrics.csv
```

## Setup

Python 3.10 or newer is recommended.

```powershell
cd data-projects/bike-sharing-demand
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python analyze.py
```

## Interpretation

`R²` indicates the proportion of variance explained within this chronological test period. MAE and RMSE use the same rental-count unit as `cnt`.

Feature importance reflects learned model associations, not causal effects. The system is tied to a historical bike-sharing context and would require external validation before operational use.

## Dataset

- [UCI Bike Sharing Dataset](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset)
- Source: UCI Machine Learning Repository
- Target: `cnt` — total hourly rentals

## Technologies

- Python
- pandas and NumPy
- Matplotlib and seaborn
- scikit-learn

## Possible improvements

- Tune Random Forest depth and leaf settings.
- Compare with gradient boosting and time-series baselines.
- Add lag and rolling-window features.
- Generate interval forecasts.
- Evaluate across multiple chronological folds.