from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
units = sorted((ROOT / "units").glob("[0-9][0-9]-*"))
assert len(units) == 24, f"Expected 24 unit directories, found {len(units)}"

for unit in units:
    for required in ("README.md", "starter.py", "starter.R", "CHECKLIST.md"):
        path = unit / required
        assert path.is_file(), f"Missing {required} in {unit.name}"

    notebooks = sorted(unit.glob("*.ipynb"))
    assert len(notebooks) == 1, (
        f"Expected one lesson-named notebook in {unit.name}, found {len(notebooks)}"
    )
    notebook_path = notebooks[0]
    notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
    assert notebook.get("nbformat") == 4, f"Invalid notebook metadata: {unit.name}"
    cells = notebook.get("cells")
    assert isinstance(cells, list) and cells, f"Notebook cells missing: {unit.name}"
    first = cells[0]
    source = first.get("source", "")
    if isinstance(source, list):
        source = "".join(source)
    assert first.get("cell_type") == "markdown" and source.strip(), (
        f"Notebook needs an opening Markdown summary: {unit.name}"
    )

for required in (
    "README.md", "curriculum/24-week-syllabus.md", "curriculum/learning-calendar.md",
    "data/DATA_SOURCES.md", "data/dataset-register.csv", "docs/SETUP.md",
    "docs/DEPLOYMENT.md", ".github/workflows/ci.yml"
):
    assert (ROOT / required).is_file(), f"Missing course file: {required}"

print("Course structure check passed: 24 lesson-named notebooks, opening summaries and core documentation.")
