import sys
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
import streamlit as st
import ui
from views.product_analysis import product_analysis
from views.sales_analytics import sales_analytics
from services import get_data, apply_filters
from src.data import DATA_FILE
from views.overview import overview, date_range
from views.home import home
from views.recommendations import recommendations_page
from views.prediction import prediction_page
from views.regional_analysis import regional_analysis
from views.explainability import explainable_ai_page

PAGES = {
    "Home": (":material/home:", "Executive summary and key business insights."),
    "Business Overview": (":material/dashboard:", "Sales performance and business health."),
    "Sales Analytics": (
    ":material/monitoring:",
    "Monthly trends and sales performance analysis."),
    "Recommendations": (":material/task_alt:", "Rule-based items for management review."),
    "Product Analysis": (
    ":material/inventory_2:",
    "Product profitability and discount exposure.",
),
    "Regional Analysis": (
    ":material/map:",
    "Regional and state-level profitability.",
),
    "Prediction": (":material/trending_up:", "Sales forecasting workspace."),
    "Explainable AI": (":material/psychology:", "SHAP model explanations."),
}


def sidebar(df):
    with st.sidebar:
        ui.brand()
        page = st.radio(
            "Navigation", list(PAGES),
            format_func=lambda p: f"{PAGES[p][0]} {p}",
        )
        st.subheader("Dataset filters")
        selections = {}
        for column in ("Year", "Region", "Category"):
            options = sorted(df[column].dropna().unique())
            selections[column] = st.multiselect(
                f"Select {column}", options, default=options, key=column,
            )
        st.caption(f"{ui.VERSION} · Superstore dataset")

    filtered = apply_filters(
        df,
        years=selections["Year"],
        regions=selections["Region"],
        categories=selections["Category"],
    )
    return page, filtered


def main():
    st.set_page_config(
        page_title="XAI Business Decision Platform",
        page_icon="📊",
        layout="wide",
    )
    ui.setup()

    df = get_data()
    page, filtered = sidebar(df)

    if filtered.empty:
        st.info(
            "No data matches the selected filters. "
            "Please select at least one Year, Region, and Category."
        )
        return

    updated = datetime.fromtimestamp(
        DATA_FILE.stat().st_mtime
    ).strftime("%d %b %Y")

    ui.header(
        page, PAGES[page][1],
        date_range(
            df if page in ("Home", "Recommendations", "Prediction", "Explainable AI")
            else filtered
        ),
        updated,
    )

    if page == "Home":
        home(df)
    elif page == "Business Overview":
        overview(filtered)
    elif page == "Recommendations":
        recommendations_page(df)
    elif page == "Prediction":
        prediction_page(df)
    elif page == "Explainable AI":
        explainable_ai_page(df)
    elif page == "Sales Analytics":
        sales_analytics(filtered)
    elif page == "Product Analysis":
        product_analysis(filtered)
    elif page == "Regional Analysis":
        regional_analysis(filtered)
if __name__ == "__main__":
    main()
