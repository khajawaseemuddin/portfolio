# Data Science & Analytics Projects

A collection of reproducible data-science portfolio projects built with Python, public UCI datasets, scikit-learn, pandas, and visualization libraries.

## Included projects

| Project | Main task | Dataset | Key output |
| --- | --- | --- | --- |
| [Student Performance Analysis](student-performance-analysis/) | Binary pass/fail classification | UCI Student Performance | Exploratory charts and hold-out classification report |
| [Bike Sharing Demand Analysis](bike-sharing-demand/) | Chronological rental-demand regression | UCI Bike Sharing | Hourly demand charts, predictions, and model metrics |
| [Bank Marketing Classification](bank-marketing-classification/) | Imbalanced binary classification | UCI Bank Marketing | Confusion matrix, ROC-AUC, and class-balance analysis |

## Shared workflow

1. Download a public UCI dataset automatically.
2. Inspect the source schema and target distribution.
3. Clean and prepare features.
4. Use a leakage-aware train/test split.
5. Fit a reproducible baseline model.
6. Generate charts and machine-readable or textual reports.
7. Document the limitations of the data and model.

## Generated outputs

Each project writes generated files to a local `outputs/` directory. These files are intended for reproducible demonstration and portfolio presentation; they are not fabricated or hand-edited metrics.

Typical outputs include:

- Distribution and relationship charts
- Confusion matrices
- Classification reports
- Regression predictions
- Feature-importance charts
- CSV metric summaries

## Run all projects

Python 3.10 or newer is recommended.

```powershell
cd data-projects/student-performance-analysis
python -m pip install -r requirements.txt
python analyze.py

cd ../bike-sharing-demand
python -m pip install -r requirements.txt
python analyze.py

cd ../bank-marketing-classification
python -m pip install -r requirements.txt
python train.py
```

Using a separate virtual environment for each project is recommended.

## Important methodology notes

- The scripts use public datasets and do not claim real-world operational readiness.
- Student-grade evaluation excludes earlier grades `G1` and `G2` to reduce direct leakage.
- Bike-sharing evaluation is chronological: the latest 20% of observations are held out.
- Bank-marketing evaluation excludes `duration` because it is known only after a call.
- Results should be interpreted as portfolio baselines, not causal findings.

## Documentation

- [Student Performance Analysis README](student-performance-analysis/README.md)
- [Bike Sharing Demand README](bike-sharing-demand/README.md)
- [Bank Marketing Classification README](bank-marketing-classification/README.md)

## Portfolio purpose

These projects demonstrate the ability to retrieve data, structure a reproducible analysis, handle mixed features and class imbalance, produce visual evidence, communicate metrics, and document limitations. The Git history reflects December 2026 development and should not be presented as work completed in an earlier academic year.