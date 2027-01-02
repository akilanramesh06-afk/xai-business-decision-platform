# Fresh Clone Verification Report

## Objective

Verify that the project can be cloned from GitHub, dependencies installed independently, and tests executed without access to local datasets or the original development environment.

## Environment

- Platform: Windows
- Python: 3.14
- Repository: xai-business-decision-platform
- Branch: main
- Commit: `bc150e8`
- Environment: Fresh virtual environment (`.venv`)

## Verification Steps

1. Cloned the repository into a new temporary directory.
2. Confirmed that `data/raw/` and `data/clean/` were absent.
3. Created a new Python virtual environment.
4. Installed dependencies using `requirements.txt`.
5. Installed `pytest-cov`.
6. Executed the complete pytest suite with coverage enabled.

## Results

| Metric | Result |
|---|---:|
| Tests collected | 180 |
| Passed | 127 |
| Skipped | 53 |
| Failed | 0 |
| Execution time | 16.39 seconds |
| Coverage without datasets | 45% |

## Skip Analysis

The 53 skipped tests depend on the original raw or cleaned Superstore datasets.

These datasets are intentionally excluded from Git using `.gitignore`.

The skip behaviour is controlled through pytest markers in `tests/conftest.py`.

## Conclusion

Fresh-clone verification completed successfully.

All 127 dataset-independent tests passed, and no unexpected failures occurred.

The repository can be cloned and tested in an independent Python environment without requiring the original local datasets.

The 45% coverage result reflects the absence of dataset-dependent test execution and should not be compared directly with the 85% full-dataset coverage result.
