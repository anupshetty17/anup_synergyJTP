"""
K-Nearest Neighbors classification: Breast Cancer Wisconsin dataset.
The supplied knn_dataset.zip is extracted automatically when needed.
"""
from pathlib import Path
import zipfile
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.impute import SimpleImputer
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report, ConfusionMatrixDisplay
)

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
ZIP_PATH = DATA_DIR / "knn_dataset.zip"
CSV_PATH = DATA_DIR / "KNNAlgorithmDataset.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)
RANDOM_STATE = 42
K_VALUES = [1, 3, 5, 7, 9, 11]

def main():
    DATA_DIR.mkdir(exist_ok=True)
    if not CSV_PATH.exists():
        if not ZIP_PATH.exists():
            raise FileNotFoundError("Place knn_dataset.zip in the project's data/ folder.")
        with zipfile.ZipFile(ZIP_PATH) as zf:
            member = next((n for n in zf.namelist() if n.endswith("KNNAlgorithmDataset.csv")), None)
            if member is None:
                raise FileNotFoundError("KNNAlgorithmDataset.csv not found inside ZIP.")
            with zf.open(member) as src, open(CSV_PATH, "wb") as dst:
                dst.write(src.read())

    df = pd.read_csv(CSV_PATH)
    print("\n--- EDA ---")
    print("Shape:", df.shape)
    print(df.head())
    print("\nMissing values:\n", df.isna().sum().sort_values(ascending=False).head(10))
    print("\nDiagnosis distribution:\n", df["diagnosis"].value_counts())
    print("\nNumeric summary:\n", df.describe().T)

    df = df.drop(columns=["id", "Unnamed: 32"], errors="ignore")
    df = df.dropna(subset=["diagnosis"])
    X = df.drop(columns="diagnosis")
    y = LabelEncoder().fit_transform(df["diagnosis"])  # B=0, M=1 alphabetically
    print("\nTarget encoding:", dict(zip(["B", "M"], [0, 1])))

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=RANDOM_STATE, stratify=y
    )

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    cv_means = []
    for k in K_VALUES:
        candidate = Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            ("knn", KNeighborsClassifier(n_neighbors=k, metric="minkowski", p=2,
                                         weights="uniform"))
        ])
        scores = cross_val_score(candidate, X_train, y_train, cv=cv, scoring="accuracy")
        cv_means.append(scores.mean())
        print(f"K={k:2d} | CV accuracy = {scores.mean():.4f} ± {scores.std():.4f}")

    best_k = K_VALUES[int(max(range(len(cv_means)), key=cv_means.__getitem__))]
    print(f"\nSelected K={best_k} (highest mean 5-fold CV accuracy)")

    final_model = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("knn", KNeighborsClassifier(n_neighbors=best_k, metric="minkowski", p=2,
                                     weights="uniform"))
    ])
    final_model.fit(X_train, y_train)
    y_pred = final_model.predict(X_test)

    print("\n--- Test metrics ---")
    print(f"Accuracy : {accuracy_score(y_test, y_pred):.4f}")
    print(f"Precision: {precision_score(y_test, y_pred, zero_division=0):.4f}")
    print(f"Recall   : {recall_score(y_test, y_pred, zero_division=0):.4f}")
    print(f"F1-score : {f1_score(y_test, y_pred, zero_division=0):.4f}")
    print("\nClassification report:\n", classification_report(
        y_test, y_pred, target_names=["Benign (B)", "Malignant (M)"], zero_division=0
    ))

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.plot(K_VALUES, cv_means, marker="o")
    ax.set_xticks(K_VALUES)
    ax.set_xlabel("K (number of neighbours)")
    ax.set_ylabel("Mean 5-fold cross-validation accuracy")
    ax.set_title("KNN: Accuracy versus K")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUT/"knn_accuracy_vs_k.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6, 5))
    ConfusionMatrixDisplay.from_predictions(
        y_test, y_pred, display_labels=["Benign", "Malignant"], cmap="Blues", ax=ax
    )
    ax.set_title(f"KNN Confusion Matrix (K={best_k})")
    fig.tight_layout()
    fig.savefig(OUT/"knn_confusion_matrix.png", dpi=150)
    plt.close(fig)

    # Display distributions for a few representative features.
    plot_df = df[["diagnosis", "radius_mean", "texture_mean", "area_mean"]].melt(
        id_vars="diagnosis", var_name="Feature", value_name="Value"
    )
    g = sns.catplot(data=plot_df, x="diagnosis", y="Value", col="Feature",
                    kind="box", sharey=False, height=4, aspect=0.9)
    g.fig.suptitle("Feature distributions by diagnosis", y=1.05)
    g.savefig(OUT/"knn_feature_distributions.png", dpi=150)
    plt.close("all")

    print(f"\nPlots saved to: {OUT}")

if __name__ == "__main__":
    main()
