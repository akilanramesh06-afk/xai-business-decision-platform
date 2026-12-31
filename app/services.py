from pathlib import Path

import pandas as pd
import streamlit as st

from src.data import load_data
from src.errors import DataError, ModelError
from src.recommendations import generate_recommendations
from src.explainability import (
    build_shap_background,
    get_shap_explainer,
)
from src.forecast import load_artifacts


@st.cache_data
def get_data():
    """Load the cleaned Superstore dataset."""
    try:
        return load_data()
    except DataError as exc:
        st.error(
            f"Data loading failed: {exc}\n\n"
            "Fix: Run `python src/clean.py` from the project root."
        )
        st.stop()


@st.cache_data
def recommendations(data):
    """Generate and cache business recommendations."""
    return generate_recommendations(data)


@st.cache_resource(show_spinner="Preparing SHAP explainer...")
def get_cached_shap_explainer(model_path, model_mtime, background_X):
    """Load the model and cache its SHAP explainer."""
    try:
        model, _ = load_artifacts(Path(model_path).parent)
        return get_shap_explainer(model, background_X)
    except ModelError as exc:
        st.error(
            f"Model loading failed: {exc}\n\n"
            "Fix: Regenerate the model artifacts using the project training script."
        )
        st.stop()
@st.cache_data
def get_shap_background_cached(data):
    """Build and cache the SHAP background dataset."""
    return build_shap_background(data)



def apply_filters(data, years=None, regions=None, categories=None):
    """Apply global dashboard filters to a dataset."""
    filtered = data.copy()

    selections = {
        "Year": years,
        "Region": regions,
        "Category": categories,
    }

    for column, values in selections.items():
        if values is not None:
            filtered = filtered[filtered[column].isin(values)]

    return filtered.copy()
