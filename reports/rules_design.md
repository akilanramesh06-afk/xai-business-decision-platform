# Business Rules Design

## Objective

Convert the Superstore analysis findings into transparent business recommendations using five deterministic rules.

All thresholds are based on historical dataset distributions and previously validated project findings. They are configurable rather than hidden inside the rules implementation.

## R1 – Loss-Making Sub-Categories

**Condition**
- Profit margin below 0%.
- Sales at least equal to the minimum materiality threshold.

**Initial minimum sales threshold:** $40,000.

**Reason:** This excludes very small revenue categories from being treated as major business priorities while retaining the three historically loss-making sub-categories.

**Expected flags:** Tables, Bookcases, Supplies.

**Recommendation:** Review pricing, costs, discounts and product mix.

## R2 – Discount Exposure

**Condition**
- Discount-band loss rate above the configured threshold.

**Initial loss-rate threshold:** 80%.

**Shared discount-band definitions:**

| Band | Discount range |
|---|---|
| None | 0% |
| Low | Greater than 0% and up to 20% |
| Mid | Greater than 20% and up to 40% |
| High | Greater than 40% |

**Validated results:**

| Band | Records | Loss rate |
|---|---:|---:|
| None | 2,644 | 0.00% |
| Low | 2,507 | 13.75% |
| Mid | 460 | 90.22% |
| High | 737 | 100.00% |

**Expected flags:** Mid and High.

**Reason:** The Mid and High bands have loss rates above the 80% threshold, while None and Low have substantially lower loss rates.

**Recommendation:** Require management approval for discounts in the Mid and High bands.

The shared discount-band definitions are implemented in `src/discount_bands.py` and reused by `src/metrics.py` to ensure consistent classification across the project.

The `Is_Loss` flag was previously verified against `Profit < 0` with zero mismatches.

## R3 – Unprofitable States

**Condition**
- State margin below 0%.
- State sales at least $50,000.

**Initial minimum sales threshold:** $50,000.

**Reason:** The sales minimum focuses attention on states with meaningful revenue exposure rather than small-volume markets.

**Expected flags:** Texas, Illinois, Pennsylvania, Ohio, Florida and North Carolina.

**Recommendation:** Review discounting strategy and product mix in the affected states.

## R4 – High Revenue, Low Positive Profit

**Condition**
- Sub-category sales above the median sub-category sales.
- Profit margin greater than or equal to 0%.
- Profit margin below the configured low-margin threshold.

**Initial low-margin threshold:** 5%.

**Reason:** This rule identifies sub-categories generating relatively high revenue but retaining only a small positive profit margin.

Machines has a margin of approximately 1.79% and qualifies under the rule.

Tables has a negative margin and is excluded because loss-making sub-categories are already addressed by R1.

**Expected flag:** Machines.

**Recommendation:** Investigate costs, pricing, discounting and product mix.

## R5 – Forecast-Driven Recommendation

**Condition**
- Compare the next month's total-level forecast with the same month in the previous year.
- Calculate the percentage change against the previous year's corresponding month.
- Use the total-level forecast only, not individual region or category forecasts.
- The trailing three-month average is included as contextual evidence.

**Threshold:** 25% absolute year-over-year change.

**Reason:** The total-level forecasting model has an observed WAPE of approximately 17.74% under the rolling-origin evaluation.

The 25% threshold is deliberately higher than this observed error to reduce recommendations triggered by relatively small forecast movements.

This is a practical business alert threshold, not a statistical confidence interval or guarantee that forecast errors will remain below 25%.

**Recommendation:**
- Forecast rise above the positive threshold: review inventory and replenishment planning.
- Forecast fall below the negative threshold: review pricing and marketing.

**Current validation:** The January 2018 forecast is $40,455.46, compared with January 2017 sales of $43,971.37. This represents a decline of approximately 8.00%, so R5 does not trigger.

The forecast month is derived dynamically from the latest available historical month.

## General Limitations

- These rules identify areas for management review; they do not prove causation.
- Thresholds are configurable and should be reviewed as new data becomes available.
- Historical findings are not guarantees of future performance.
- Forecast-driven recommendations are subject to model error.
- The 25% R5 threshold is a practical alert threshold based on historical evaluation, not a guarantee of forecast accuracy.
- The dataset contains no inventory or stock-level information, so actual inventory allocation and replenishment quantities cannot be determined from these records alone.
## Rule Boundary Definitions and Test Evidence

The following table documents the exact comparison operators implemented in `src/rules.py`. Boundary tests are maintained in `tests/test_rule_boundaries.py`.

| Rule | Condition | Boundary behaviour |
|---|---|---|
| R1 | Profit margin < 0% AND sales >= $40,000 | Exactly $40,000 qualifies. Zero margin does not qualify. |
| R2 | Loss rate > 80% | Exactly 80% does not qualify. |
| R3 | Profit margin < 0% AND sales >= $50,000 | Exactly $50,000 qualifies. Zero margin does not qualify. |
| R4 | Sales > median AND margin >= 0% AND margin < 5% | Sales equal to the median are excluded. Zero margin qualifies. A 5% margin is excluded. |
| R5 | Absolute forecast change > 25% | Exactly +25% and -25% are excluded. Changes beyond either boundary qualify. |

### Boundary Test Results

- **R1:** Sales of $39,999 are excluded; $40,000 and $40,001 qualify when the margin is negative.
- **R2:** Loss rates of 79.99% and 80% are excluded; 80.01% qualifies.
- **R3:** Sales of $49,999 are excluded; $50,000 and $50,001 qualify when the margin is negative.
- **R4:** A zero margin and 4.99% margin qualify when sales exceed the median. Margins of 5% and 5.01% are excluded.
- **R5:** Changes of -25.01% and +25.01% qualify. Changes of -25%, -24.99%, +24.99% and +25% are excluded.

### Verification

All five rules have dedicated boundary tests. The tests verify threshold inclusivity, exclusivity and expected recommendation behaviour.

Run the boundary suite using:

```bash
python -m pytest tests/test_rule_boundaries.py -v
```

The tests are designed to prevent accidental changes to business-rule thresholds during future development.