# Machine Learning Algorithms – Task 8

This project is part of my machine learning practice. I implemented three commonly used machine learning algorithms and tested them on different datasets.

The main aim was to understand how these algorithms work, prepare the data, train models, evaluate their performance and visualise the results.

## Algorithms covered

### 1. K-Nearest Neighbours (KNN) – Classification

- Dataset: Breast Cancer Wisconsin Dataset
- Target: Benign or Malignant
- Tested different values of K using 5-fold cross-validation.
- Selected K = 3 based on the cross-validation results.

**Results:**
- Accuracy: 93.86%
- Precision: 97.30%
- Recall: 85.71%
- F1-score: 91.14%

The project also includes an accuracy-versus-K graph, a confusion matrix and feature distribution plots.

### 2. Logistic Regression – Classification

- Dataset: Australian Weather Dataset
- Target: RainTomorrow (Yes/No)
- Removed the RISK_MM column to avoid target leakage.
- Handled missing values and prepared the features before training.

**Results:**
- Accuracy: 79.53%
- Precision: 52.54%
- Recall: 77.74%
- F1-score: 62.70%
- ROC-AUC: 87.18%

The model gives more importance to identifying rainy days, which helps explain its higher recall and comparatively lower precision.

Visualisations include the confusion matrix, ROC curve and target distribution.

### 3. K-Means – Clustering

- Dataset: UCI Air Quality Dataset
- Records: 9,357
- Numerical features used: 12
- Tested cluster values from K = 2 to K = 10.
- Replaced the dataset's -200 missing-value markers with missing values.
- Used median imputation and feature scaling.

**Results:**
- Selected K: 2
- Silhouette score: 0.3242
- Cluster 0: 3,128 records
- Cluster 1: 6,229 records

K = 2 had the highest silhouette score among the tested values. The project includes an elbow graph, silhouette graph, PCA cluster visualisation and cluster assignments.

## Project structure

```text
task8/
├── src/
│   ├── knn_classification.py
│   ├── logistic_regression.py
│   └── kmeans_clustering.py
├── data/
├── outputs/
├── README.md
├── requirements.txt
└── .gitignore
```

## Requirements

- Python 3
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- OpenPyXL
- SciPy

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Datasets

The datasets are not included in this repository to keep its size manageable.

Download and place the files in the `data/` directory:

1. **Breast Cancer Wisconsin:** Use the dataset from the UCI Machine Learning Repository or the original Kaggle dataset used for this project. The script expects `KNNAlgorithmDataset.csv`.
2. **Australian Weather:** https://rattle.togaware.com/weatherAUS.csv  
   Save as `weatherAUS.csv`.
3. **UCI Air Quality:** https://archive.ics.uci.edu/static/public/360/air+quality.zip  
   Extract the archive and place `AirQualityUCI.xlsx` in `data/`.

## Running the project

Run the commands from the project root directory:

```bash
python src/knn_classification.py
python src/logistic_regression.py
python src/kmeans_clustering.py
```

Generated graphs and results are saved in the `outputs/` directory.

## What I learned

While working on this project, I got practical experience with classification and clustering. I also learned why preprocessing matters, how to handle missing values, how to scale features and how different evaluation metrics help us understand model performance.

The results are from the particular datasets and train-test settings used in these scripts. They should not be treated as a guarantee of performance on new data.
