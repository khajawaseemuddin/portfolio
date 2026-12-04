# Bike Sharing Demand Analysis

Time-aware exploratory analysis and a regression baseline using the UCI Bike Sharing hourly dataset.

## Questions
- How does rental demand vary by hour, weekday and season?
- How are weather conditions associated with demand?
- How well can a model estimate hourly rentals on a later time period?

## Method
The script downloads the hourly dataset, creates calendar features, visualizes demand patterns and trains a Random Forest regressor. Observations are sorted by date and the latest 20% are held out for testing. The target is cnt. The casual and registered component columns are excluded because they sum to the target and would cause target leakage.

## Run
    python -m venv .venv
    # Windows: .venv\Scripts\activate
    # macOS/Linux: source .venv/bin/activate
    pip install -r requirements.txt
    python analyze.py

Charts and metrics are saved under outputs/.

## Dataset
UCI Machine Learning Repository: https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset

## Limitations
This is a historical dataset from a specific bike-sharing system and period. Feature importance indicates model association, not causation. External validation would be needed before operational use.