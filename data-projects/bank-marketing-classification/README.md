# Bank Marketing Classification

A classification workflow using the UCI Bank Marketing dataset. The target is whether a contacted client subscribed to a term deposit.

## Workflow
- Download and inspect the UCI dataset and class balance.
- Separate numeric and categorical columns.
- Build preprocessing with imputation, scaling and one-hot encoding.
- Train a class-weighted logistic-regression baseline.
- Evaluate using precision, recall, F1, ROC-AUC and a confusion matrix.

The duration field is excluded: it is only known after a call and can make a model appear more useful than it would be for pre-call targeting.

## Run
    python -m venv .venv
    # Windows: .venv\Scripts\activate
    # macOS/Linux: source .venv/bin/activate
    pip install -r requirements.txt
    python train.py

Outputs are saved under outputs/.

## Dataset
UCI Machine Learning Repository: https://archive.ics.uci.edu/dataset/222/bank+marketing

## Limitations and responsible use
This is a learning exercise on historical campaign data from one Portuguese bank. It does not establish causal effects and should not be used for real customer eligibility or credit decisions. Temporal and external validation would be required before operational use.