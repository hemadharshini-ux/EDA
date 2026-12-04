
import streamlit as st
import pandas as pd
import plotly.express as px


def show_data_quality(df):

    st.header("🧹 Data Quality Analysis")
    st.write("Identify missing data, duplicate records and outliers.")

    # ---------------- MISSING VALUES ----------------
    st.subheader("1. Missing Value Analysis")

    missing_df = pd.DataFrame({
        "Column": df.columns,
        "Missing Count": df.isnull().sum().values,
        "Missing Percentage": (
            df.isnull().sum().values / len(df) * 100
            if len(df) > 0 else 0
        )
    })

    st.dataframe(missing_df, use_container_width=True)

    fig = px.bar(
        missing_df,
        x="Column",
        y="Missing Count",
        title="Missing Values in Each Column"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ---------------- DUPLICATES ----------------
    st.subheader("2. Duplicate Record Analysis")

    duplicate_count = int(df.duplicated().sum())

    st.metric("Total Duplicate Rows", duplicate_count)

    if duplicate_count > 0:
        st.warning("Duplicate records were found.")
        st.dataframe(df[df.duplicated(keep=False)], use_container_width=True)
    else:
        st.success("No duplicate records found.")

    # ---------------- OUTLIERS ----------------
    st.subheader("3. Outlier Detection (IQR Method)")

    numeric_cols = df.select_dtypes(include="number").columns.tolist()

    if not numeric_cols:
        st.info("No numerical columns available for outlier analysis.")
        return

    column = st.selectbox(
        "Choose a Numerical Column",
        numeric_cols,
        key="quality_outlier_column"
    )

    values = df[column].dropna()

    if values.empty:
        st.warning("This column has no valid numeric values.")
        return

    # Calculate quartiles
    q1 = values.quantile(0.25)
    q3 = values.quantile(0.75)
    iqr = q3 - q1

    # Calculate boundaries
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr

    # Detect outliers
    outliers = df[
        (df[column] < lower_bound) |
        (df[column] > upper_bound)
    ]

    col1, col2, col3 = st.columns(3)

    col1.metric("Lower Bound", round(float(lower_bound), 2))
    col2.metric("Upper Bound", round(float(upper_bound), 2))
    col3.metric("Outlier Count", len(outliers))

    # Box plot
    fig = px.box(
        df,
        y=column,
        points="outliers",
        title=f"Outlier Analysis - {column}"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Show outlier rows
    if not outliers.empty:
        st.subheader("Detected Outlier Records")
        st.dataframe(outliers, use_container_width=True)
    else:
        st.success("No outliers detected.")
