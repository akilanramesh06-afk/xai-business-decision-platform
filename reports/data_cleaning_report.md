## Data Cleaning Results

### Dataset Overview

- Original dataset shape: 9,994 rows × 21 columns
- Cleaned dataset shape: 9,994 rows × 29 columns
- Rows removed: 0
- Missing values in the original dataset: 0
- Full-row duplicate records: 0
- Duplicate Row IDs: 0
- Business-key duplicate rows: 8

### Duplicate Analysis

No exact full-row duplicates were found.

Eight rows shared the same Order ID and Product ID combinations. These records had different transaction values, such as quantity, sales and profit. They were retained because they represent potentially separate transaction lines rather than exact duplicate records.

### Data Validation

All six validation rules passed:

| Validation rule | Violations |
|---|---:|
| Ship Date < Order Date | 0 |
| Sales <= 0 | 0 |
| Quantity <= 0 | 0 |
| Discount outside 0–1 | 0 |
| Profit > Sales | 0 |
| Order ID length != 14 | 0 |
| **Total violations** | **0** |

### Shipping Duration Analysis

The Shipping_Days column was generated using the difference between Ship Date and Order Date.

- Average: 3.96 days
- Median: 4 days
- Minimum: 0 days
- Maximum: 7 days

### Extreme Value Analysis

The cleaning script identified 2,120 statistically extreme rows, representing 21.21% of the dataset.

These rows were flagged rather than automatically deleted because extreme sales and profit values may represent genuine business transactions.

### Final Result

The cleaned dataset contains 9,994 rows and 29 columns. All six validation rules passed, and no rows were removed during cleaning.