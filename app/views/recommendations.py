import streamlit as st

import charts
import ui
from services import recommendations

def recommendations_page(df):
    records, forecast = recommendations(df)
    st.info("Rules run on the full 2014-2017 history, because their thresholds "
            "were set on it. Sidebar dataset filters do not apply here.")
    severity = records["severity"].value_counts()
    ui.kpi_cards([
        ("📋", "Total", len(records), "All five rules", charts.BLUE),
        ("🔴", "High severity", severity.get("High", 0), "Review first", "#F87171"),
        ("🟡", "Medium severity", severity.get("Medium", 0), "Investigate", "#FBBF24"),
    ])
    st.write("")
    selected = records
    filters = (("severity", "Severity"), ("rule_id", "Rule ID"), ("level", "Entity type"))
    for box, (column, label) in zip(st.columns(3), filters):
        chosen = box.multiselect(label, sorted(records[column].unique()),
                                 placeholder="All")
        if chosen:
            selected = selected[selected[column].isin(chosen)]
    st.caption(f"Showing {len(selected)} of {len(records)}")
    if selected.empty:
        st.warning("No recommendations match these filters.")
    for rule_id, group in selected.groupby("rule_id"):
        st.subheader(f"{rule_id} · {len(group)}")
        columns = st.columns(2)
        for i, row in enumerate(group.to_dict("records")):
            with columns[i % 2]:
                ui.recommendation_card(row)
    if "R5" not in set(records["rule_id"]):
        change = forecast.iloc[0]["change_vs_last_year_pct"]
        st.caption(f"R5 (forecast change) not triggered: January 2018 forecast is "
                   f"{change:.2f}% vs January 2017, within ±25%.")



