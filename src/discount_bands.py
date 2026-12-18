"""Shared discount-band definitions used across project notebooks."""

import numpy as np
import pandas as pd

DISCOUNT_BAND_ORDER = ["None", "Low", "Mid", "High", "Unknown"]


def add_discount_band(data):
    """Return a copy with ordered Discount_Band labels.

    Rules:
    - None: discount == 0
    - Low: 0 < discount <= 0.20
    - Mid: 0.20 < discount <= 0.40
    - High: discount > 0.40
    - Unknown: missing or otherwise unclassified discount
    """
    if "Discount" not in data.columns:
        raise ValueError("Input data must contain a Discount column")

    result = data.copy()
    discount = pd.to_numeric(result["Discount"], errors="coerce")

    conditions = [
        discount.eq(0),
        discount.gt(0) & discount.le(0.20),
        discount.gt(0.20) & discount.le(0.40),
        discount.gt(0.40),
    ]
    result["Discount_Band"] = pd.Categorical(
        np.select(conditions, DISCOUNT_BAND_ORDER[:4], default="Unknown"),
        categories=DISCOUNT_BAND_ORDER,
        ordered=True,
    )
    return result
