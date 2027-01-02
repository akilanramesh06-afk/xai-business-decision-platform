
import ast
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent

def test_no_duplicate_test_function_names():
    duplicates = {}

    for file_path in TESTS_DIR.glob("test_*.py"):
        tree = ast.parse(file_path.read_text(encoding="utf-8"))

        names = [
            node.name
            for node in tree.body
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
            and node.name.startswith("test_")
        ]

        seen = set()

        for name in names:
            if name in seen:
                duplicates.setdefault(file_path.name, []).append(name)

            seen.add(name)

    assert not duplicates, f"Duplicate test functions found: {duplicates}"