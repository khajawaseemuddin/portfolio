"""Time-aware analysis and baseline demand model for UCI Bike Sharing."""
from __future__ import annotations
import io
import zipfile
from pathlib import Path
from urllib.request import urlopen
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

DATA_URL = "https://archive.ics.uci.edu/static/public/275/bike+sharing+dataset.zip"
OUT = Path("outputs")

def load_data():
    with urlopen(DATA_URL, timeout=60) as response:
        archive = zipfile.ZipFile(io.BytesIO(response.read()))
    with archive.open("hour.csv") as csv_file:
        df = pd.read_csv(csv_file)
    df["dteday"] = pd.to_datetime(df["dteday"])
    return df.sort_values(["dteday", "hr"]).reset_index(drop=True)

def main():
    OUT.mkdir(exist_ok=True)
    sns.set_theme(style="whitegrid")
    df = load_data()
    print("Shape:", df.shape)
    print(df[["dteday", "hr", "season", "weathersit", "temp", "hum", "windspeed", "cnt"]].describe().T)
    df["year"] = df["dteday"].dt.year
    df["month"] = df["dteday"].dt.month
    df["dayofweek"] = df["dteday"].dt.dayofweek
    df["is_weekend"] = (df["dayofweek"] >= 5).astype(int)

    hourly = df.groupby("hr", as_index=False)["cnt"].mean()
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.lineplot(data=hourly, x="hr", y="cnt", marker="o", ax=ax)
    ax.set(title="Average bike rentals by hour", xlabel="Hour of day", ylabel="Average rentals")
    fig.tight_layout(); fig.savefig(OUT / "average_rentals_by_hour.png", dpi=160); plt.close(fig)

    weekday = df.groupby("dayofweek", as_index=False)["cnt"].mean()
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.barplot(data=weekday, x="dayofweek", y="cnt", ax=ax)
    ax.set(title="Average rentals by day of week", xlabel="Day (Monday=0)", ylabel="Average rentals")
    fig.tight_layout(); fig.savefig(OUT / "average_rentals_by_weekday.png", dpi=160); plt.close(fig)

    # casual and registered directly sum to cnt, so they are excluded.
    features = ["season", "yr", "mnth", "hr", "holiday", "weekday", "workingday",
                "weathersit", "temp", "atemp", "hum", "windspeed",
                "year", "month", "dayofweek", "is_weekend"]
    X, y = df[features], df["cnt"]
    split = int(len(df) * 0.80)
    X_train, X_test = X.iloc[:split], X.iloc[split:]
    y_train, y_test = y.iloc[:split], y.iloc[split:]
    model = RandomForestRegressor(n_estimators=300, min_samples_leaf=2, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    metrics = {
        "MAE": mean_absolute_error(y_test, predictions),
        "RMSE": mean_squared_error(y_test, predictions) ** 0.5,
        "R2": r2_score(y_test, predictions),
    }
    print("Chronological hold-out metrics:", metrics)
    pd.DataFrame({"actual": y_test.to_numpy(), "predicted": predictions}).to_csv(OUT / "test_predictions.csv", index=False)
    pd.Series(metrics, name="value").to_csv(OUT / "metrics.csv")
    importance = pd.Series(model.feature_importances_, index=features).sort_values().tail(12)
    fig, ax = plt.subplots(figsize=(9, 6))
    importance.plot(kind="barh", ax=ax)
    ax.set(title="Random Forest feature importance", xlabel="Importance")
    fig.tight_layout(); fig.savefig(OUT / "feature_importance.png", dpi=160); plt.close(fig)
    print("Outputs saved to", OUT.resolve())

if __name__ == "__main__":
    main()
