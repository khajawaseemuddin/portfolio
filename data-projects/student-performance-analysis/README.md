# Student Performance Analysis

An introductory data-science workflow using the UCI Student Performance dataset for Portuguese secondary-school students.

## Questions
- How are final grades distributed?
- How do study time, absences and selected background variables relate to final grades?
- Can a baseline model identify students likely to pass using non-grade attributes?

## Method
The script downloads the dataset, checks data types and missing values, explores grade distributions and selected relationships, and trains a preprocessing plus logistic-regression pipeline. It reports accuracy, precision, recall, F1 and a confusion matrix.

The model excludes G1 and G2 (earlier period grades) to avoid using near-direct proxies for the final grade. Pass is defined as G3 >= 10. This is a learning baseline, not a validated intervention or a tool for making decisions about students.

## Run
    python -m venv .venv
    # Windows: .venv\Scripts\activate
    # macOS/Linux: source .venv/bin/activate
    pip install -r requirements.txt
    python analyze.py

Outputs are saved to outputs/.

## Dataset
UCI Machine Learning Repository: https://archive.ics.uci.edu/dataset/320/student+performance

## Limitations
The dataset is relatively small and represents a specific educational context. Relationships are not causal and results should not be generalized to other schools or used for consequential student assessment.