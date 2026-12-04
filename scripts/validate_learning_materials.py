"""Static integrity checks for the 24 paired Python/R learning units."""
from __future__ import annotations

import ast
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
units = sorted((ROOT / "units").glob("[0-9][0-9]-*"))
errors: list[str] = []
checks = 0


def require(condition: bool, message: str) -> None:
    global checks
    checks += 1
    if not condition:
        errors.append(message)


require(len(units) == 24, f"Expected 24 units, found {len(units)}")
for unit in units:
    for name in ("README.md", "starter.py", "starter.R", "starter.ipynb", "CHECKLIST.md"):
        require((unit / name).is_file(), f"{unit.name}: missing {name}")
    py_file = unit / "starter.py"
    if py_file.exists():
        try:
            ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
            checks += 1
        except (OSError, SyntaxError) as exc:
            errors.append(f"{py_file.relative_to(ROOT)}: {exc}")
    notebook = unit / "starter.ipynb"
    if notebook.exists():
        try:
            data = json.loads(notebook.read_text(encoding="utf-8"))
            require(data.get("nbformat") == 4, f"{unit.name}: notebook must use nbformat 4")
            require(bool(data.get("cells")), f"{unit.name}: notebook has no cells")
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{notebook.relative_to(ROOT)}: invalid JSON ({exc})")

print(f"Academy static validation: {checks} checks across {len(units)} units.")
if errors:
    print(f"FAILED: {len(errors)} issue(s)")
    for error in errors:
        print(f" - {error}")
    sys.exit(1)
print("PASSED: required unit files, Python syntax and notebook structure.")
print("NOTE: this does not execute every notebook or validate statistical conclusions.")
