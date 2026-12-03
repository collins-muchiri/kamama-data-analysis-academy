"""Week 11: Statistical Inference: Tests, Confidence Intervals & Bootstrap
Run from the repository root. Put licensed datasets under data/raw/ locally.
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "raw"
OUTPUT_DIR = ROOT / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def load_data(path: Path) -> pd.DataFrame:
    """Load a CSV and fail clearly if the expected local file is absent."""
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}. See this unit's README and data/DATA_SOURCES.md."
        )
    return pd.read_csv(path)

def main() -> None:
    # TODO: Set the local file name after confirming the dataset terms.
    data_path = DATA_DIR / "REPLACE_WITH_APPROVED_DATA.csv"
    if not data_path.exists():
        print("Starter ready. Download the approved dataset and update data_path.")
        return
    df = load_data(data_path)
    print("Shape:", df.shape)
    print(df.head())
    # TODO: Complete the steps in this unit's README.
    # TODO: Add validation checks, labelled outputs and a reproducibility note.

if __name__ == "__main__":
    main()
