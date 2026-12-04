"""Leakage-aware baseline classification for the UCI Bank Marketing dataset."""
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
from sklearn.metrics import ConfusionMatrixDisplay, accuracy_score, classification_report, f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

DATA_URL = "https://archive.ics.uci.edu/static/public/222/bank+marketing.zip"
OUT = Path("outputs")

def load_data():
    with urlopen(DATA_URL, timeout=60) as response:
        archive = zipfile.ZipFile(io.BytesIO(response.read()))
    with archive.open("bank-full.csv") as csv_file:
        return pd.read_csv(csv_file, sep=";")

def main():
    OUT.mkdir(exist_ok=True)
    sns.set_theme(style="whitegrid")
    df = load_data()
    print("Shape:", df.shape)
    print("Target balance:\n", df["y"].value_counts())
    print("Missing values:\n", df.isna().sum().sort_values(ascending=False).head(10))

    fig, ax = plt.subplots(figsize=(6, 4))
    sns.countplot(data=df, x="y", ax=ax)
    ax.set(title="Term-deposit subscription class balance", xlabel="Subscribed", ylabel="Clients")
    fig.tight_layout(); fig.savefig(OUT / "target_class_balance.png", dpi=160); plt.close(fig)

    # duration is post-contact information, so it is excluded from pre-call features.
    X = df.drop(columns=["y", "duration"])
    y = (df["y"] == "yes").astype(int)
    categorical = X.select_dtypes(include=["object", "category"]).columns.tolist()
    numeric = X.select_dtypes(exclude=["object", "category"]).columns.tolist()
    numeric_pipe = Pipeline([("imputer", SimpleImputer(strategy="median")), ("scaler", StandardScaler())])
    categorical_pipe = Pipeline([("imputer", SimpleImputer(strategy="most_frequent")), ("encoder", OneHotEncoder(handle_unknown="ignore"))])
    preprocess = ColumnTransformer([("numeric", numeric_pipe, numeric), ("categorical", categorical_pipe, categorical)])
    model = Pipeline([("preprocess", preprocess), ("classifier", LogisticRegression(max_iter=2000, class_weight="balanced"))])
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, 1]
    metrics = {
        "accuracy": accuracy_score(y_test, predictions),
        "precision": precision_score(y_test, predictions, zero_division=0),
        "recall": recall_score(y_test, predictions, zero_division=0),
        "f1": f1_score(y_test, predictions, zero_division=0),
        "roc_auc": roc_auc_score(y_test, probabilities),
    }
    print("Hold-out metrics:", metrics)
    report = classification_report(y_test, predictions, target_names=["no", "yes"], zero_division=0)
    print(report)
    (OUT / "classification_report.txt").write_text(str(metrics) + "\n\n" + report, encoding="utf-8")
    ConfusionMatrixDisplay.from_predictions(y_test, predictions, display_labels=["No", "Yes"], cmap="Blues")
    plt.title("Bank marketing — hold-out confusion matrix")
    plt.tight_layout(); plt.savefig(OUT / "confusion_matrix.png", dpi=160); plt.close()
    print("Outputs saved to", OUT.resolve())

if __name__ == "__main__":
    main()
