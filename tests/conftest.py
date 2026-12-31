from pathlib import Path

import pytest


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_FILE = PROJECT_ROOT / "data" / "clean" / "superstore_clean.csv"
RAW_FILE = PROJECT_ROOT / "data" / "raw" / "Sample - Superstore.csv"


def pytest_collection_modifyitems(items):
    for item in items:
        if item.get_closest_marker("requires_data"):
            if not DATA_FILE.is_file():
                item.add_marker(
                    pytest.mark.skip(
                        reason="Cleaned dataset is not available"
                    )
                )

        if item.get_closest_marker("requires_raw"):
            if not RAW_FILE.is_file():
                item.add_marker(
                    pytest.mark.skip(
                        reason="Raw Superstore dataset is not available"
                    )
                )