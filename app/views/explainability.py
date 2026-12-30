from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

from src.explain import explain_prediction, group_shap_contributions
from src.explainability import (
    calculate_shap_explanation as calculate_shap_values,
    calculate_global_shap_importance as calculate_global_importance,
)
from src.features import build_monthly_panel, add_features
from src.forecast import load_artifacts

from services import (
    get_shap_background_cached,
    get_cached_shap_explainer,
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]

def explainable_ai_page(df):
    st.subheader("Explainable AI")
    st.info(
        "This page uses the complete historical dataset. "
        "Global sidebar filters do not change SHAP calculations. "
        "Use the Region and Category selectors below to explore explanations."
    )
    st.caption(
        "Understand which factors influence the model's sales forecast."
    )

    # Build historical panel
    panel = add_features(build_monthly_panel(df))

    # Load trained model
    model, features = load_artifacts()

    # Select series
    col1, col2 = st.columns(2)

    with col1:
        region = st.selectbox(
            "Select Region",
            sorted(df["Region"].dropna().unique()),
            key="shap_region"
        )

    with col2:
        category = st.selectbox(
            "Select Category",
            sorted(df["Category"].dropna().unique()),
            key="shap_category"
        )

    try:
        background_X = get_shap_background_cached(df)

        model_path = PROJECT_ROOT / "models" / "sales_model.joblib"

        explainer = get_cached_shap_explainer(
            str(model_path),
            model_path.stat().st_mtime,
            background_X
        )

        X, shap_values, raw_prediction = calculate_shap_values(
            region,
            category,
            panel,
            model,
            features,
            background_X,
            explainer
        )

        # Extract SHAP values and baseline
        shap_row = shap_values[0]
        base_value = float(
            np.asarray(shap_values.base_values).reshape(-1)[0]
        )

        grouped = group_shap_contributions(shap_row, features)

        explanation = explain_prediction(
            shap_row,
            base_value,
            features
        )

    except Exception as error:
        st.error(f"Could not generate explanation: {error}")
        return

    displayed_forecast = max(raw_prediction, 0.0)

    st.metric(
        "Forecast",
        f"${displayed_forecast:,.2f}"
    )

    st.caption(
        "Forecast source: shared Version 2 OLS model "
        "through src/forecast.py."
    )

    st.divider()

    # Grouped SHAP contribution chart
    st.subheader("What influenced this forecast?")

    contribution_data = pd.DataFrame(
        [
            {"Factor": name, "Contribution": value}
            for name, value in grouped.items()
        ]
    )

    contribution_data["Absolute"] = (
        contribution_data["Contribution"].abs()
    )

    contribution_data = contribution_data.sort_values(
        "Absolute",
        ascending=True
    )

    fig, ax = plt.subplots(figsize=(10, 4.5))

    colors = [
        "#34D399" if value >= 0 else "#F87171"
        for value in contribution_data["Contribution"]
    ]

    ax.barh(
        contribution_data["Factor"],
        contribution_data["Contribution"],
        color=colors
    )

    ax.axvline(0, color="white", linewidth=0.8)
    ax.set_xlabel("SHAP contribution (USD)")
    ax.set_title("Grouped Feature Contributions")
    ax.grid(axis="x", alpha=0.2)

    st.pyplot(fig)
    plt.close(fig)

    st.caption(
        "Positive contributions increase the forecast relative to "
        "the baseline. Negative contributions decrease it."
    )

    # Human-readable explanation
    st.subheader("Prediction explanation")
    st.text(explanation)

    # Detailed feature contributions
    st.subheader("Detailed feature contributions")

    with st.expander("View all 18 model features"):
        detailed = pd.DataFrame({
            "Feature": features,
            "SHAP Contribution": np.asarray(shap_row.values)
        })

        detailed["Direction"] = np.where(
            detailed["SHAP Contribution"] >= 0,
            "Positive",
            "Negative"
        )

        detailed["Absolute Contribution"] = (
            detailed["SHAP Contribution"].abs()
        )

        detailed = detailed.sort_values(
            "Absolute Contribution",
            ascending=False
        )

        st.dataframe(
            detailed[
                ["Feature", "SHAP Contribution", "Direction"]
            ],
            hide_index=True,
            width="stretch",
            column_config={
                "SHAP Contribution": st.column_config.NumberColumn(
                    "Contribution (USD)",
                    format="$%.2f"
                )
            }
        )

    st.info(
        "SHAP values explain how each input feature moves the model "
        "prediction away from its average training prediction. "
        "They describe model behaviour, not proof of causation."
    )
    st.divider()

    # Global SHAP importance
    st.subheader("Global Feature Importance")

    st.caption(
        "Average absolute SHAP contributions across the historical dataset."
    )

    try:
        background_X = get_shap_background_cached(df)

        model_path = PROJECT_ROOT / "models" / "sales_model.joblib"

        explainer = get_cached_shap_explainer(
            str(model_path),
            model_path.stat().st_mtime,
            background_X
        )

        global_importance = calculate_global_importance(
            background_X,
            model,
            features,
            explainer
        )

        fig, ax = plt.subplots(figsize=(10, 5))

        global_importance.plot(
            kind="barh",
            ax=ax,
            color="#3B82F6"
        )

        ax.set_title("Global SHAP Importance by Business Factor")
        ax.set_xlabel("Mean absolute SHAP contribution (USD)")
        ax.set_ylabel("Business Factor")
        ax.grid(axis="x", alpha=0.2)

        fig.tight_layout()

        # Save the grouped chart without overwriting the original
        output_dir = PROJECT_ROOT / "reports" / "figures"
        output_dir.mkdir(parents=True, exist_ok=True)

        output_path = output_dir / "global_shap_grouped_importance.png"

        fig.savefig(
            output_path,
            dpi=300,
            bbox_inches="tight"
        )

        st.pyplot(fig)
        plt.close(fig)

        st.caption(
            f"Grouped global SHAP chart saved to: "
            f"{output_path.relative_to(PROJECT_ROOT)}"
        )

    except Exception as error:
        st.error(f"Could not calculate global SHAP importance: {error}")



