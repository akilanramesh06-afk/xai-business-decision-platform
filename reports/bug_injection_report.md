# Day 19 - Bug Injection and Mutation Testing Report

## 1. Objective

The objective of bug-injection testing is to evaluate whether the automated test suite can detect intentional defects in business-rule implementations.

Three temporary defects were introduced into `src/rules.py`. Each defect was tested against its corresponding boundary test and subsequently restored.

## 2. Experiment 1: R2 Discount Exposure

**Original condition:**

`loss_rate_pct > threshold`

**Injected defect:**

`loss_rate_pct >= threshold`

**Expected behaviour:** A loss rate of exactly 80% must not trigger a recommendation.

**Test executed:**

`tests/test_rule_boundaries.py::test_r2_loss_rate_boundary`

**Observed result:** Test failed as expected. The injected defect incorrectly included the exact 80% case.

**Conclusion:** The boundary test successfully detected the incorrect inclusive comparison.

## 3. Experiment 2: R1 Loss-Making Sub-Categories

**Original condition:**

`sales >= threshold`

**Injected defect:**

`sales > threshold`

**Expected behaviour:** A sub-category with exactly $40,000 in sales must qualify when its profit margin is negative.

**Test executed:**

`tests/test_rule_boundaries.py::test_r1_sales_boundary`

**Observed result:** Test failed as expected. The exact $40,000 case was incorrectly excluded.

**Conclusion:** The boundary test successfully detected the incorrect exclusive comparison.

## 4. Experiment 3: R5 Forecast Change

**Original condition:**

`abs(change) <= threshold`

**Injected defect:**

`abs(change) < threshold`

**Expected behaviour:** Forecast changes of exactly +25% and -25% must not trigger recommendations.

**Test executed:**

`tests/test_rule_boundaries.py::test_r5_forecast_change_boundary[-25-False]`

**Observed result:** Test failed as expected. An exact -25% change incorrectly generated a recommendation.

**Conclusion:** The boundary test successfully detected the incorrect threshold comparison.

## 5. Experiment Summary

| Experiment | Injected defect | Test result |
|---|---|---|
| R2 | `>` changed to `>=` | Defect detected |
| R1 | `>=` changed to `>` | Defect detected |
| R5 | `<=` changed to `<` | Defect detected |

All three injected defects were detected by their respective automated tests.

## 6. Restoration and Regression Verification

After each experiment, the original `src/rules.py` file was restored from a temporary backup.

The corresponding regression test was rerun after restoration.

The final boundary suite should pass all 10 tests.

## 7. Conclusion

The bug-injection experiments demonstrate that the project's automated boundary tests can detect changes that would otherwise alter business recommendation behaviour.

The experiments provide evidence that the test suite protects important inclusive and exclusive business-rule thresholds.

These experiments are limited to three deliberately selected comparison-operator mutations and do not establish complete mutation-test coverage of the application.