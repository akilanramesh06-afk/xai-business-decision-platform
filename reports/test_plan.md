# Day 19 - Software Testing and Reliability Plan

## 1. Objective

The objective of Day 19 is to improve the reliability, correctness and maintainability of the XAI Business Decision Platform through systematic software testing.

Testing focuses on:
- Data integrity and validation.
- Missing and corrupted file handling.
- Forecast input validation.
- Recommendation-rule boundary conditions.
- Model training and evaluation.
- Dashboard functionality.
- Regression prevention.
- Independent data reconciliation.

## 2. Testing Strategy

The project uses pytest for automated testing.

The following testing approaches are applied:

| Testing type | Purpose |
|---|---|
| Unit testing | Verify individual functions |
| Integration testing | Verify interactions between project modules |
| Boundary testing | Test values at and around thresholds |
| Negative testing | Verify handling of invalid inputs |
| Data-quality testing | Detect invalid or inconsistent records |
| Regression testing | Ensure existing functionality remains correct |
| Reconciliation testing | Compare independently calculated dataset metrics |

## 3. Test Suites

### 3.1 Data and Data Quality

Files:
- `tests/test_data_quality.py`
- `tests/test_raw_reconciliation.py`
- `tests/test_errors.py`

Coverage:
- Missing values.
- Invalid dates.
- Shipping-date consistency.
- Positive sales and quantity.
- Discount boundaries.
- Profit constraints.
- Shipping-day limits.
- Expected dataset dimensions.
- Postal-code length.
- Text encoding integrity.
- Discount-band counts.
- Independent raw CSV reconciliation.
- Missing and invalid data files.

### 3.2 Forecasting

Files:
- `tests/test_forecast.py`
- `tests/test_forecast_validation.py`
- `tests/test_validate.py`

Coverage:
- Feature generation.
- Missing input columns.
- Invalid numeric values.
- Invalid months.
- Unknown regions and categories.
- Non-finite values.
- Feature ordering and reordered columns.
- Invalid forecast inputs.
- Invalid model predictions.
- Forecast overrides.
- Rolling-origin validation.

### 3.3 Recommendation Rules

Files:
- `tests/test_rules.py`
- `tests/test_rule_boundaries.py`

Coverage:
- Loss-making sub-categories.
- Discount exposure.
- Unprofitable states.
- High-revenue, low-margin sub-categories.
- Forecast-driven recommendations.
- Inclusive and exclusive threshold boundaries.

### 3.4 Dashboard and Application

Files:
- `tests/test_dashboard.py`
- `tests/test_home.py`
- `tests/test_prediction.py`

Coverage:
- Dashboard data handling.
- Home-page functionality.
- Prediction workflows.
- User-selected regions and categories.
- What-if prediction behaviour.

### 3.5 Model and Supporting Modules

Files:
- `tests/test_train.py`
- `tests/test_visualise.py`
- `tests/test_analytics.py`
- `tests/test_metrics.py`
- `tests/test_test_integrity.py`

Coverage:
- Model training.
- Visualisation functions.
- Analytics calculations.
- Business metrics.
- Duplicate test-function detection.

## 4. Boundary Testing Matrix

| Rule | Boundary | Expected behaviour |
|---|---|---|
| R1 | Sales = $40,000 | Included if margin is negative |
| R2 | Loss rate = 80% | Excluded |
| R3 | Sales = $50,000 | Included if margin is negative |
| R4 | Margin = 0% | Included if sales exceed median |
| R4 | Margin = 5% | Excluded |
| R5 | Change = +25% or -25% | Excluded |
| R5 | Absolute change > 25% | Included |

Detailed boundary behaviour is documented in `reports/rules_design.md`.

## 5. Error Handling Tests

The application should handle:
- Missing cleaned datasets.
- Missing model artifacts.
- Missing feature files.
- Corrupted model files.
- Invalid feature definitions.
- Duplicate model features.
- Feature-count mismatches.
- Empty filtered datasets.
- Invalid forecast inputs.

Expected behaviour is a controlled error rather than an unhandled application crash.

## 6. Data Reconciliation

Independent reconciliation checks include:

| Metric | Expected result |
|---|---:|
| Records | 9,994 |
| Sales | $2,297,200.86 |
| Profit | $286,397.02 |
| Quantity | 37,873 |
| Distinct orders | 5,009 |
| Loss records | 1,871 |

Regional and category-level results are also checked.

See `reports/reconciliation.md` for the reconciliation details and outstanding MySQL and Power BI verification.

## 7. Test Execution Commands

Run the complete test suite:

```bash
python -m pytest -v
```

Run a specific test module:

```bash
python -m pytest tests/test_data_quality.py -v
```

Run tests with coverage:

```bash
python -m pytest --cov=src --cov=app --cov-report=term-missing
```

Generate an HTML coverage report:

```bash
python -m pytest --cov=src --cov=app --cov-report=html
```

The HTML report is generated in the `htmlcov` directory.

## 8. Dataset-Dependent Tests

Some tests require the cleaned or raw Superstore dataset.

The project uses custom pytest markers:
- `requires_data`
- `requires_raw`

When the required dataset is unavailable, the corresponding tests are skipped through `tests/conftest.py`.

A fresh-clone test should complete without unexpected failures, even when local datasets are unavailable.

## 9. Acceptance Criteria

The Day 19 testing work is considered complete when:

1. All available automated tests pass.
2. Dataset-dependent tests skip correctly when source files are unavailable.
3. No duplicate test-function names exist.
4. Boundary conditions are tested and documented.
5. Invalid inputs produce controlled errors.
6. Independent raw-data reconciliation passes.
7. Model feature ordering is verified.
8. Coverage results are generated and recorded.
9. Controlled bug-injection experiments are documented.
10. CI testing is configured.

## 10. Limitations

- Tests using local datasets depend on dataset availability.
- Passing unit tests does not guarantee real-world model accuracy.
- External MySQL and Power BI reconciliation requires live verification.
- Model performance is evaluated using historical data and does not guarantee future accuracy.
- Automated tests cannot replace manual usability testing of the dashboard.

## 11. Conclusion

The testing strategy combines unit, integration, negative, boundary, data-quality and reconciliation testing.

The objective is to establish a reliable foundation for the platform while making failures easier to detect, reproduce and correct.