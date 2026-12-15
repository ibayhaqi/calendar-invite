import importlib.util
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("main", ROOT / "main.py")
main = importlib.util.module_from_spec(spec)
spec.loader.exec_module(main)

EXPECTED = (
    "Training Your $40K-Cheaper Replacement (HR Announces Your "
    "'Voluntary' Exit Friday — Act Surprised At The All-Hands)"
)


def test_exact_text():
    assert main.ENTRY == EXPECTED


def test_gate_1_to_160_chars_including_newline():
    assert 1 <= len(main.ENTRY) <= 160
    assert len(main.ENTRY) + 1 <= 160  # trailing newline written to file
    assert main.ENTRY.strip()


def test_beats_present():
    # Named stake + concrete money flow + systemic consequence.
    for beat in ("$40K-Cheaper", "Replacement", "HR", "'Voluntary'", "Friday", "Act Surprised", "All-Hands"):
        assert beat in main.ENTRY


def test_program_writes_entry_txt(tmp_path):
    out = tmp_path / "entry.txt"
    subprocess.run(
        [sys.executable, "-P", "-s", str(ROOT / "main.py"), str(out)],
        check=True,
    )
    text = out.read_text(encoding="utf-8")
    assert text == EXPECTED + "\n"
    assert 1 <= len(text) <= 160
