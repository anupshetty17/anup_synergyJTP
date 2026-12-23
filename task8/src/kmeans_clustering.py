"""
K-Means clustering: UCI Air Quality dataset.
Place the original AirQualityUCI.xlsx in ../data/.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.decomposition import PCA

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "AirQualityUCI.xlsx"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)
RANDOM_STATE = 42
K_VALUES = range(2, 11)
MISSING_THRESHOLD = 0.60  # remove features with >60% missing values

def main():
    if not DATA.exists():
        raise FileNotFoundError(
            f"{DATA} not found. Place the original Excel workbook in data/."
        )

    df = pd.read_excel(DATA, sheet_name="AirQualityUCI")
    # Some copies include trailing empty columns or whitespace in column names.
    df.columns = [str(c).strip() for c in df.columns]
    df = df.dropna(axis=1, how="all")
    print("\n--- EDA ---")
    print("Shape:", df.shape)
    print(df.head())
    print("\nDtypes:\n", df.dtypes)
    missing_pct = df.isna().mean().mul(100).sort_values(ascending=False)
    print("\nMissing values (%):\n", missing_pct.round(2))

    # The UCI file encodes missing sensor/reference readings as -200.
    # Convert this sentinel to NaN before calculating missingness/imputing.
    numeric_cols = df.select_dtypes(include=np.number).columns.tolist()
    df[numeric_cols] = df[numeric_cols].replace(-200, np.nan)
    missing_pct = df[numeric_cols].isna().mean()
    print("\nMissing % after converting -200 sentinel:\n",
          (missing_pct*100).sort_values(ascending=False).round(2))

    # Date and Time are intentionally excluded from the initial numerical model.
    features = df[numeric_cols].copy()
    excessive = missing_pct[missing_pct > MISSING_THRESHOLD].index.tolist()
    if excessive:
        print("\nDropping features with >60% missing:", excessive)
        features = features.drop(columns=excessive)
    features = features.dropna(axis=1, how="all")

    # Imputation and scaling are fitted on all rows because this is an unsupervised
    # exploratory clustering task with no held-out target labels.
    prep = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])
    X_scaled = prep.fit_transform(features)
    print("\nFeatures used:", features.columns.tolist())
    print("Clustering matrix:", X_scaled.shape)

    inertias, silhouettes = [], []
    for k in K_VALUES:
        km = KMeans(n_clusters=k, random_state=RANDOM_STATE, n_init=10)
        labels = km.fit_predict(X_scaled)
        inertias.append(km.inertia_)
        silhouettes.append(silhouette_score(
            X_scaled, labels, sample_size=min(3000, len(X_scaled)),
            random_state=RANDOM_STATE
        ))
        print(f"K={k}: inertia={km.inertia_:.2f}, silhouette={silhouettes[-1]:.4f}")

    # Choose K by the highest silhouette score among the tested values.
    best_k = list(K_VALUES)[int(np.argmax(silhouettes))]
    print(f"\nSelected K={best_k} (highest silhouette among K=2..10)")

    final_model = KMeans(n_clusters=best_k, random_state=RANDOM_STATE, n_init=10)
    cluster_labels = final_model.fit_predict(X_scaled)
    final_silhouette = silhouette_score(
        X_scaled, cluster_labels, sample_size=min(3000, len(X_scaled)),
        random_state=RANDOM_STATE
    )
    print(f"Final silhouette score: {final_silhouette:.4f}")
    print("\nCluster counts:\n", pd.Series(cluster_labels).value_counts().sort_index())

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.plot(list(K_VALUES), inertias, marker="o")
    ax.set_xlabel("Number of clusters (K)")
    ax.set_ylabel("Inertia")
    ax.set_title("K-Means Elbow Method")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUT/"kmeans_elbow.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.plot(list(K_VALUES), silhouettes, marker="o")
    ax.set_xlabel("Number of clusters (K)")
    ax.set_ylabel("Silhouette score")
    ax.set_title("Silhouette Score versus K")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUT/"kmeans_silhouette.png", dpi=150)
    plt.close(fig)

    # PCA is only for plotting; K-Means was fitted in the original scaled feature space.
    pca = PCA(n_components=2, random_state=RANDOM_STATE)
    X_2d = pca.fit_transform(X_scaled)
    fig, ax = plt.subplots(figsize=(8, 6))
    scatter = ax.scatter(X_2d[:, 0], X_2d[:, 1], c=cluster_labels,
                         cmap="viridis", s=8, alpha=0.6)
    ax.set_xlabel("Principal Component 1")
    ax.set_ylabel("Principal Component 2")
    ax.set_title(f"K-Means clusters visualized with PCA (K={best_k})")
    fig.colorbar(scatter, ax=ax, label="Cluster")
    fig.tight_layout()
    fig.savefig(OUT/"kmeans_pca_clusters.png", dpi=150)
    plt.close(fig)

    # Save assignments for downstream inspection.
    result = df.copy()
    result["Cluster"] = cluster_labels
    result.to_csv(OUT/"air_quality_cluster_assignments.csv", index=False)
    print(f"\nPlots and cluster assignments saved to: {OUT}")

if __name__ == "__main__":
    main()
