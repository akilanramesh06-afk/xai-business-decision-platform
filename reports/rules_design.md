# Business Rules Design

## Objective

Convert the Superstore analysis findings into transparent business recommendations using five deterministic rules.

All thresholds are based on historical dataset distributions and previously validated project findings. They are configurable rather than hidden inside the rules implementation.

## R1 – Loss-Making Sub-Categories

**Condition**
- Profit margin below 0%.
- Sales above a minimum materiality threshold.

**Initial minimum sales threshold:** $40,000.

**Reason:** This excludes very small revenue categories from being treated as major business priorities while retaining the three historically loss-making sub-categories.

**Expected flags:** Tables, Bookcases, Supplies.

## R2 – Discount Exposure

**Condition**
- Mid and High discount bands have loss rates above the configured threshold.

**Initial loss-rate threshold:** 80%.

**Reason:** The historical analysis shows that loss rates are approximately 90% in the Mid band and 100% in the High band. The None and Low bands have substantially lower loss rates.

**Recommendation:** Require management approval for discounts in the Mid and High bands.

**Validation note:** The current Mid-band calculation contains 471 rows, of which 426 are loss-making, giving a loss rate of 90.45%. The `Is_Loss` flag was verified against `Profit < 0` with zero mismatches. The earlier recorded figure of 90.22% is therefore not reproduced by the current band definition. The current calculation will be used consistently in the rules engine.

## R3 – Unprofitable States

**Condition**
- State margin below 0%.
- State sales at least $50,000.

**Reason:** The sales minimum focuses attention on states with meaningful revenue exposure rather than small-volume markets.

**Expected flags:** Texas, Illinois, Pennsylvania, Ohio, Florida, North Carolina.

**Recommendation:** Review discounting strategy and product mix in the affected states.

## R4 – High Revenue, Low Profit

**Condition**
- Sub-category sales above the median sub-category sales.
- Profit margin below the configured low-margin threshold.

**Initial low-margin threshold:** 5%.

**Reason:** A 5% margin threshold highlights high-revenue categories with weak profitability. Machines has a margin of approximately 1.79%, while Tables also qualifies because it has negative profitability.

**Expected candidates under this initial threshold:** Machines and Tables.

**Recommendation:** Investigate costs, pricing, discounting and product mix.

## R5 – Forecast-Driven Recommendation

**Condition**
- Compare the next month's total-level forecast with the same month last year and the trailing three-month average.
- Use the total-level forecast only, not individual region or category forecasts.

**Threshold:** To be finalised after calculating the total-level model error and selecting a threshold larger than that error.

**Reason:** Forecast-driven recommendations should only trigger when the predicted movement is large enough to be meaningful relative to model uncertainty.

**Recommendation:**
- Forecast rise above the threshold: review inventory and replenishment planning.
- Forecast fall below the negative threshold: review pricing and marketing.

## General Limitations

- These rules identify areas for management review; they do not prove causation.
- Thresholds are configurable and should be reviewed as new data becomes available.
- Historical findings are not guarantees of future performance.
- Forecast-driven recommendations are subject to model error.
