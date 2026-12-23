"""
Logistic Regression: Australian Weather (RainTomorrow)
Place weatherAUS.csv in ../data/ before running.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report, roc_auc_score,
    ConfusionMatrixDisplay, RocCurveDisplay
)

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "weatherAUS.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)
RANDOM_STATE = 42

def main():
    if not DATA.exists():
        raise FileNotFoundError(
            f"{DATA} not found. Download the original weatherAUS.csv and place it in data/."
        )

    df = pd.read_csv(DATA)
    print("\n--- EDA ---")
    print("Shape:", df.shape)
    print(df.head())
    print("\nDtypes:\n", df.dtypes)
    print("\nMissing values (%):\n", (df.isna().mean()*100).sort_values(ascending=False).round(2))
    print("\nTarget distribution:\n", df["RainTomorrow"].value_counts(dropna=False))
    print("\nNumeric summary:\n", df.describe(include="number").T)

    # Target must be known; remove rows without it. RISK_MM directly leaks
    # tomorrow's rainfall amount, so it is excluded. Date is omitted rather
    # than using an unprocessed timestamp as a predictor.
    df = df.dropna(subset=["RainTomorrow"]).copy()
    df = df[df["RainTomorrow"].isin(["Yes", "No"])]
    y = df["RainTomorrow"].map({"No": 0, "Yes": 1})
    X = df.drop(columns=["RainTomorrow", "RISK_MM", "Date"], errors="ignore")

    # Remove columns that contain no usable values.
    X = X.dropna(axis=1, how="all")
    numeric_features = X.select_dtypes(include=["number"]).columns.tolist()
    categorical_features = X.select_dtypes(exclude=["number"]).columns.tolist()

    numeric_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])
    categorical_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ])
    preprocessor = ColumnTransformer([
        ("num", numeric_pipe, numeric_features),
        ("cat", categorical_pipe, categorical_features)
    ])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=RANDOM_STATE, stratify=y
    )

    model = Pipeline([
        ("preprocessor", preprocessor),
        ("classifier", LogisticRegression(
            max_iter=2000, class_weight="balanced", random_state=RANDOM_STATE
        ))
    ])
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]

    print("\n--- Test metrics (positive class = RainTomorrow Yes) ---")
    print(f"Accuracy : {accuracy_score(y_test, y_pred):.4f}")
    print(f"Precision: {precision_score(y_test, y_pred, zero_division=0):.4f}")
    print(f"Recall   : {recall_score(y_test, y_pred, zero_division=0):.4f}")
    print(f"F1-score : {f1_score(y_test, y_pred, zero_division=0):.4f}")
    print(f"ROC-AUC  : {roc_auc_score(y_test, y_prob):.4f}")
    print("\nClassification report:\n", classification_report(
        y_test, y_pred, target_names=["No", "Yes"], zero_division=0
    ))

    fig, ax = plt.subplots(figsize=(6, 5))
    ConfusionMatrixDisplay.from_predictions(
        y_test, y_pred, display_labels=["No", "Yes"], cmap="Blues", ax=ax
    )
    ax.set_title("Logistic Regression - Confusion Matrix")
    fig.tight_layout()
    fig.savefig(OUT/"logistic_confusion_matrix.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6, 5))
    RocCurveDisplay.from_predictions(y_test, y_prob, ax=ax)
    ax.set_title("Logistic Regression - ROC Curve")
    fig.tight_layout()
    fig.savefig(OUT/"logistic_roc_curve.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6, 4))
    sns.countplot(data=df, x="RainTomorrow", order=["No", "Yes"], ax=ax)
    ax.set_title("RainTomorrow Class Distribution")
    fig.tight_layout()
    fig.savefig(OUT/"logistic_target_distribution.png", dpi=150)
    plt.close(fig)

    print(f"\nPlots saved to: {OUT}")

if __name__ == "__main__":
    main()
