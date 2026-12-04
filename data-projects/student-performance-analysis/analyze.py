"""Explore the UCI Student Performance dataset and fit a baseline model."""
from __future__ import annotations
import io
import zipfile
from pathlib import Path
from urllib.request import urlopen
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, ConfusionMatrixDisplay, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

DATA_URL = "https://archive.ics.uci.edu/static/public/320/student+performance.zip"
OUT = Path("outputs")

def load_data():
    with urlopen(DATA_URL, timeout=60) as response:
        archive = zipfile.ZipFile(io.BytesIO(response.read()))
    with archive.open("student-mat.csv") as csv_file:
        return pd.read_csv(csv_file, sep=";")

def main():
    OUT.mkdir(exist_ok=True)
    sns.set_theme(style="whitegrid")
    df = load_data()
    print("Shape:", df.shape)
    print(df.info())
    print("Missing values:\n", df.isna().sum().sort_values(ascending=False).head(10))
    print(df.describe(include="all").T)

    df["passed"] = (df["G3"] >= 10).astype(int)
    print("Pass/fail counts:\n", df["passed"].value_counts())

    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(data=df, x="G3", bins=21, discrete=True, ax=ax)
    ax.set(title="Distribution of final mathematics grades", xlabel="Final grade (G3)")
    fig.tight_layout(); fig.savefig(OUT / "final_grade_distribution.png", dpi=160); plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 5))
    sns.boxplot(data=df, x="studytime", y="G3", ax=ax)
    ax.set(title="Final grade by weekly study-time category", xlabel="Study time category", ylabel="Final grade")
    fig.tight_layout(); fig.savefig(OUT / "grade_by_study_time.png", dpi=160); plt.close(fig)

    corr = df.select_dtypes(include="number").corr(numeric_only=True)
    fig, ax = plt.subplots(figsize=(11, 8))
    sns.heatmap(corr, cmap="vlag", center=0, ax=ax)
    ax.set_title("Correlation matrix (numeric variables)")
    fig.tight_layout(); fig.savefig(OUT / "numeric_correlation_heatmap.png", dpi=160); plt.close(fig)

    # G1 and G2 are excluded to avoid near-direct grade leakage.
    X = df.drop(columns=["G1", "G2", "G3", "passed"])
    y = df["passed"]
    categorical = X.select_dtypes(include=["object", "category"]).columns.tolist()
    numeric = X.select_dtypes(exclude=["object", "category"]).columns.tolist()
    numeric_pipe = Pipeline([("imputer", SimpleImputer(strategy="median")), ("scaler", StandardScaler())])
    categorical_pipe = Pipeline([("imputer", SimpleImputer(strategy="most_frequent")), ("encoder", OneHotEncoder(handle_unknown="ignore"))])
    preprocess = ColumnTransformer([("numeric", numeric_pipe, numeric), ("categorical", categorical_pipe, categorical)])
    model = Pipeline([("preprocess", preprocess), ("classifier", LogisticRegression(max_iter=2000, class_weight="balanced"))])
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    metrics = {
        "accuracy": accuracy_score(y_test, predictions),
        "precision": precision_score(y_test, predictions, zero_division=0),
        "recall": recall_score(y_test, predictions, zero_division=0),
        "f1": f1_score(y_test, predictions, zero_division=0),
    }
    print("Hold-out metrics:", metrics)
    report = classification_report(y_test, predictions, target_names=["fail", "pass"], zero_division=0)
    print(report)
    (OUT / "classification_report.txt").write_text(str(metrics) + "\n\n" + report, encoding="utf-8")
    ConfusionMatrixDisplay.from_predictions(y_test, predictions, display_labels=["Fail", "Pass"], cmap="Blues")
    plt.title("Pass/fail classification — hold-out set")
    plt.tight_layout(); plt.savefig(OUT / "confusion_matrix.png", dpi=160); plt.close()
    print("Outputs saved to", OUT.resolve())

if __name__ == "__main__":
    main()
