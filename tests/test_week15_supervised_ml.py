from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
STARTER_PATH = ROOT / "units" / "15-supervised-machine-learning" / "starter.py"
SPEC = spec_from_file_location("week15_starter", STARTER_PATH)
week15 = module_from_spec(SPEC)
assert SPEC is not None and SPEC.loader is not None
SPEC.loader.exec_module(week15)


def sample_data() -> pd.DataFrame:
    ages = list(range(18, 118))
    return pd.DataFrame(
        {
            "age": ages,
            "job": ["admin" if age % 2 else "technician" for age in ages],
            "duration": [90 + age for age in ages],
            "y": ["yes" if age >= 68 else "no" for age in ages],
        }
    )


def test_prepare_features_maps_target_and_excludes_duration():
    X, y = week15.prepare_features(sample_data())

    assert "y" not in X.columns
    assert "duration" not in X.columns
    assert set(y.unique()) == {0, 1}
    assert len(X) == len(y)


def test_prepare_features_rejects_unexpected_target_labels():
    data = sample_data()
    data.loc[0, "y"] = "maybe"

    with pytest.raises(ValueError, match="yes/no"):
        week15.prepare_features(data)


def test_load_data_infers_semicolon_delimiter(tmp_path):
    path = tmp_path / "bank.csv"
    path.write_text("age;job;y\n35;admin;yes\n42;services;no\n", encoding="utf-8")

    loaded = week15.load_data(path)

    assert loaded.columns.tolist() == ["age", "job", "y"]
    assert len(loaded) == 2


def test_run_analysis_returns_baseline_and_model_metrics():
    results = week15.run_analysis(sample_data())

    assert set(results["model"]) == {"baseline", "logistic_regression"}
    assert {"cv_roc_auc_mean", "precision", "recall", "f1", "roc_auc", "brier_score"} <= set(results.columns)
    assert results["roc_auc"].between(0, 1).all()
