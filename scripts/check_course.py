from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
units = sorted((ROOT / "units").glob("[0-9][0-9]-*"))
assert len(units) == 24, f"Expected 24 unit directories, found {len(units)}"

for unit in units:
    for required in ("README.md", "starter.py", "starter.R", "starter.ipynb", "CHECKLIST.md"):
        path = unit / required
        assert path.is_file(), f"Missing {required} in {unit.name}"
    notebook = json.loads((unit / "starter.ipynb").read_text(encoding="utf-8"))
    assert notebook.get("nbformat") == 4, f"Invalid notebook metadata: {unit.name}"
    assert isinstance(notebook.get("cells"), list), f"Notebook cells missing: {unit.name}"

for required in (
    "README.md", "curriculum/24-week-syllabus.md", "curriculum/learning-calendar.md",
    "data/DATA_SOURCES.md", "data/dataset-register.csv", "docs/SETUP.md",
    "docs/DEPLOYMENT.md", ".github/workflows/ci.yml"
):
    assert (ROOT / required).is_file(), f"Missing course file: {required}"

print("Course structure check passed: 24 paired units, valid notebooks and core documentation.")
