"""Week 15: Supervised Machine Learning.

Run from the repository root. Place the approved UCI Bank Marketing CSV in
data/raw/ and review its licence and provenance before analysis.

The workflow deliberately excludes the duration column: call duration is only
known after a call ends and would leak information into a prediction made
beforehand.
"""
from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    brier_score_loss,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "raw"
OUTPUT_DIR = ROOT / "data" / "processed"
DATA_FILE = "bank-additional-full.csv"
TARGET = "y"
LEAKAGE_COLUMNS = ("duration",)
RANDOM_STATE = 42


def load_data(path: Path) -> pd.DataFrame:
    """Load the semicolon- or comma-delimited UCI CSV."""
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}. See this unit's README and "
            "data/DATA_SOURCES.md for source and licence requirements."
        )
    # UCI Bank Marketing files are commonly semicolon-delimited. Let pandas
    # infer the delimiter so this starter accepts the comma variant too.
    return pd.read_csv(path, sep=None, engine="python")


def prepare_features(
    data: pd.DataFrame,
    target: str = TARGET,
    excluded: tuple[str, ...] = LEAKAGE_COLUMNS,
) -> tuple[pd.DataFrame, pd.Series]:
    """Separate the binary target and remove post-outcome leakage columns."""
    if target not in data.columns:
        raise ValueError(f"Target column {target!r} is missing.")
    if data[target].isna().any():
        raise ValueError("Target contains missing values; investigate before modelling.")

    labels = data[target].astype(str).str.strip().str.lower()
    unexpected = set(labels.unique()) - {"yes", "no"}
    if unexpected:
        raise ValueError(f"Expected yes/no target labels; found {sorted(unexpected)}.")

    y = labels.map({"no": 0, "yes": 1}).astype("int64")
    X = data.drop(columns=[target, *[c for c in excluded if c in data.columns]])
    if X.empty:
        raise ValueError("No predictor columns remain after target/leakage removal.")
    return X, y


def build_preprocessor(X: pd.DataFrame) -> ColumnTransformer:
    """Fit imputers, scaling and encoding inside each model pipeline."""
    numeric = X.select_dtypes(include="number").columns.tolist()
    categorical = X.select_dtypes(exclude="number").columns.tolist()

    numeric_steps = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )
    categorical_steps = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]
    )
    return ColumnTransformer(
        transformers=[
            ("numeric", numeric_steps, numeric),
            ("categorical", categorical_steps, categorical),
        ],
        remainder="drop",
    )


def build_models(X: pd.DataFrame) -> dict[str, Pipeline]:
    """Return a naive baseline and a regularised logistic-regression pipeline."""
    return {
        "baseline": Pipeline(
            steps=[
                ("preprocess", build_preprocessor(X)),
                ("model", DummyClassifier(strategy="prior")),
            ]
        ),
        "logistic_regression": Pipeline(
            steps=[
                ("preprocess", build_preprocessor(X)),
                ("model", LogisticRegression(max_iter=1_000, class_weight="balanced")),
            ]
        ),
    }


def evaluate(
    model: Pipeline, X_test: pd.DataFrame, y_test: pd.Series
) -> dict[str, float]:
    """Calculate holdout metrics; positive class is campaign response 'yes'."""
    predictions = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, 1]
    return {
        "accuracy": float(accuracy_score(y_test, predictions)),
        "precision": float(precision_score(y_test, predictions, zero_division=0)),
        "recall": float(recall_score(y_test, predictions, zero_division=0)),
        "f1": float(f1_score(y_test, predictions, zero_division=0)),
        "roc_auc": float(roc_auc_score(y_test, probabilities)),
        "brier_score": float(brier_score_loss(y_test, probabilities)),
    }


def run_analysis(data: pd.DataFrame) -> pd.DataFrame:
    """Compare baseline and logistic regression using train-only CV and holdout."""
    X, y = prepare_features(data)
    if y.value_counts().min() < 5:
        raise ValueError("At least five examples per target class are required for 5-fold CV.")

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=RANDOM_STATE,
        stratify=y,
    )
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    scoring = {"roc_auc": "roc_auc", "precision": "precision", "recall": "recall"}

    rows = []
    for name, model in build_models(X_train).items():
        cv_results = cross_validate(
            model, X_train, y_train, cv=cv, scoring=scoring, error_score="raise"
        )
        model.fit(X_train, y_train)
        holdout = evaluate(model, X_test, y_test)
        rows.append(
            {
                "model": name,
                "cv_roc_auc_mean": float(cv_results["test_roc_auc"].mean()),
                "cv_precision_mean": float(cv_results["test_precision"].mean()),
                "cv_recall_mean": float(cv_results["test_recall"].mean()),
                **holdout,
            }
        )
    return pd.DataFrame(rows).sort_values("roc_auc", ascending=False)


def main() -> None:
    data_path = DATA_DIR / DATA_FILE
    if not data_path.exists():
        print(
            f"Starter ready. Place the approved UCI Bank Marketing file at {data_path} "
            "after reviewing its licence and provenance."
        )
        return

    results = run_analysis(load_data(data_path))
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = OUTPUT_DIR / "week15_model_comparison.csv"
    results.to_csv(output_path, index=False)
    print(results.to_string(index=False))
    print(f"\nSaved model comparison to {output_path}")
    print(
        "\nNext tasks: add a tree ensemble, calibration analysis, threshold "
        "consequences, subgroup error analysis and a model card."
    )


if __name__ == "__main__":
    main()
