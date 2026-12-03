from pathlib import Path
import subprocess
import sys

def test_course_structure():
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [sys.executable, str(root / "scripts" / "check_course.py")],
        capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stdout + result.stderr
