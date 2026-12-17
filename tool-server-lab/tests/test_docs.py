"""Working tests (not stubs): the project's documents exist and have content."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


# Proves: README.md exists at the project root and is not empty.
def test_readme_exists_and_not_empty():
    readme = PROJECT_ROOT / "README.md"
    assert readme.is_file()
    assert readme.read_text(encoding="utf-8").strip()


# Proves: LEARNING.md exists at the project root and is not empty.
def test_learning_exists_and_not_empty():
    learning = PROJECT_ROOT / "LEARNING.md"
    assert learning.is_file()
    assert learning.read_text(encoding="utf-8").strip()
