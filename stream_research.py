# -*- coding: utf-8 -*-
"""
Created on Sun Feb  1 23:48:28 2026

@author: Keem
"""

import streamlit as st
import pandas as pd

# -----------------------------
# Page configuration
# -----------------------------
st.set_page_config(
    page_title="Soil Spectroscopy & Machine Learning Research",
    layout="wide"
)

# -----------------------------
# Title & Introduction
# -----------------------------
st.title("🌱 Predicting Soil Properties Using Spectroscopy & Machine Learning")

st.markdown("""
This Streamlit app presents my **research profile and modelling results** focused on  
**predicting soil properties using VNIR–SWIR and MIR spectroscopy combined with machine learning algorithms**.
""")

# -----------------------------
# Researcher Profile
# -----------------------------
st.header("👩🏽‍🔬 Researcher Profile")

name = "Nomaxabiso Ngogodo"
field = "Soil Spectroscopy & Machine Learning"
institution = "University of Johannesburg"

col1, col2 = st.columns([2, 1])

with col1:
    st.write(f"**Name:** {name}")
    st.write(f"**Field of Research:** {field}")
    st.write(f"**Institution:** {institution}")
    st.write("""
    **Research Focus:**
    - Soil property prediction (pH, texture, micronutrients)
    - MIR & VNIR–SWIR spectroscopy
    - Machine learning models (PLSR, SVM)
    - Feature selection and spectral pre-processing
    """)

with col2:
    st.image(
        "https://cdn.pixabay.com/photo/2016/11/29/05/55/soil-1867356_1280.jpg",
        caption="Soil spectroscopy & analysis",
        use_container_width=True
    )

# -----------------------------
# Research Workflow Section
# -----------------------------
st.header("🔬 Research Workflow")

st.markdown("""
1. **Soil sample collection and laboratory reference analysis**  
2. **Spectral data acquisition (MIR / VNIR–SWIR)**  
3. **Spectral pre-processing (Savitzky–Golay, SNV, MSC, etc.)**  
4. **Model development using PLSR and SVM**  
5. **Model evaluation using RMSE, R², CCC, and RPIQ**
""")

# -----------------------------
# Model Results Section
# -----------------------------
st.header("📊 Model Performance Results")

uploaded_metrics = st.file_uploader(
    "Upload a CSV file containing model performance metrics",
    type="csv"
)

if uploaded_metrics:
    metrics_df = pd.read_csv(uploaded_metrics)

    st.subheader("📁 Uploaded Model Metrics")
    st.dataframe(metrics_df, use_container_width=True)

    # -------------------------
    # Filter options
    # -------------------------
    st.subheader("🔍 Filter Results")

    model_filter = st.multiselect(
        "Select Model(s)",
        options=metrics_df["Model"].unique(),
        default=metrics_df["Model"].unique()
    )

    filtered_df = metrics_df[metrics_df["Model"].isin(model_filter)]

    st.dataframe(filtered_df, use_container_width=True)

    # -------------------------
    # Visualisation
    # -------------------------
    st.subheader("📈 Model Performance Comparison")

    metric_to_plot = st.selectbox(
        "Select performance metric to visualise",
        ["RMSE", "R2", "CCC", "RPIQ"]
    )

    if metric_to_plot in filtered_df.columns:
        st.bar_chart(
            filtered_df.set_index("Model")[metric_to_plot]
        )
    else:
        st.warning(f"Column '{metric_to_plot}' not found in the dataset.")

else:
    st.info("Please upload a CSV file containing your PLSR and SVM model results.")

# -----------------------------
# Key Findings Section
# -----------------------------
st.header("🧠 Key Findings")

st.markdown("""
- MIR spectroscopy generally outperformed VNIR–SWIR for most soil properties  
- PLSR performed better for chemically driven properties such as soil pH  
- SVM showed superior performance for soil texture prediction  
- Spectral pre-processing improved non-linear model performance in several cases  
""")

# -----------------------------
# Contact Section
# -----------------------------
st.header("📬 Contact Information")

email = "your.email@institution.ac.za"
st.write(f"If you would like to collaborate or learn more, feel free to contact me at **{email}**.")
