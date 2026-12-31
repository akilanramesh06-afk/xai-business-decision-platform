
import re

import pandas as pd

from src.insights import build_insights


def synthetic_data():
    """Create a small dataset for testing dynamic insights."""
    return pd.DataFrame(
        {
            "Order ID": ["ORD-001", "ORD-002", "ORD-003", "ORD-004"],
            "Region": ["North", "North", "South", "South"],
            "Category": [
                "Furniture",
                "Technology",
                "Furniture",
                "Technology",
            ],
            "Sub-Category": ["Tables", "Phones", "Chairs", "Laptops"],
            "Sales": [100.0, 200.0, 300.0, 400.0],
            "Profit": [-20.0, 60.0, 90.0, 80.0],
            "Discount": [0.10, 0.50, 0.10, 0.50],
            "Is_Loss": [True, False, False, True],
        }
    )


def test_insights_change_when_dataset_changes():
    data = synthetic_data()
    original_insights = build_insights(data)

    changed_data = data.copy()

    # Change regional sales leadership.
    changed_data.loc[
        changed_data["Region"] == "North", "Sales"
    ] = [1000.0, 1200.0]

    changed_data.loc[
        changed_data["Region"] == "South", "Sales"
    ] = [100.0, 100.0]

    changed_insights = build_insights(changed_data)

    assert original_insights != changed_insights
    assert "South leads regional sales" in original_insights[0][0]
    assert "North leads regional sales" in changed_insights[0][0]


def test_insights_contain_no_unformatted_numbers():
    insights = build_insights(synthetic_data())

    for message, destination in insights:
        # Remove correctly formatted monetary values and percentages.
        remaining_text = re.sub(
            r"-?\$[\d,]+\.\d{2}|-?\d+\.\d{2}%",
            "",
            message,
        )

        assert not re.search(r"\d", remaining_text), (
            f"Unformatted number found in insight: {message}"
        )

        assert destination.strip()
