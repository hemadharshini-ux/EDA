
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from scipy import stats


def show_statistics(df):

    st.header("🧪 Statistical Analysis")

    numeric_cols = df.select_dtypes(include=np.number).columns.tolist()
    categorical_cols = df.select_dtypes(
        exclude=np.number
    ).columns.tolist()

    # ---------------- DESCRIPTIVE STATISTICS ----------------
    st.subheader("1. Descriptive Statistics")

    if numeric_cols:
        descriptive = df[numeric_cols].describe().T
        st.dataframe(descriptive, use_container_width=True)
    else:
        st.info("No numerical columns available.")
        return

    # ---------------- CORRELATION ----------------
    st.subheader("2. Correlation Analysis")

    if len(numeric_cols) >= 2:

        correlation = df[numeric_cols].corr()

        fig = px.imshow(
            correlation,
            text_auto=".2f",
            color_continuous_scale="RdBu_r",
            title="Correlation Matrix",
            aspect="auto"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.write("Correlation Values")
        st.dataframe(correlation, use_container_width=True)

    else:
        st.info("At least 2 numerical columns are required for correlation.")

    # ---------------- HYPOTHESIS TEST ----------------
    st.subheader("3. Hypothesis Testing (Independent T-Test)")

    st.write(
        "Compare the mean of a numerical variable between two groups."
    )

    if not categorical_cols:
        st.info("No categorical columns available for group comparison.")
        return

    group_column = st.selectbox(
        "Select Group Column",
        categorical_cols,
        key="stats_group_column"
    )

    metric_column = st.selectbox(
        "Select Numerical Column",
        numeric_cols,
        key="stats_metric_column"
    )

    groups = df[group_column].dropna().unique().tolist()

    if len(groups) < 2:
        st.warning("This column must contain at least two groups.")
        return

    group_a = st.selectbox(
        "Select Group A",
        groups,
        index=0,
        key="stats_group_a"
    )

    group_b = st.selectbox(
        "Select Group B",
        groups,
        index=1,
        key="stats_group_b"
    )

    if st.button("Run Hypothesis Test"):

        if group_a == group_b:
            st.warning("Select two different groups.")
        else:
            data_a = df.loc[
                df[group_column] == group_a, metric_column
            ].dropna()

            data_b = df.loc[
                df[group_column] == group_b, metric_column
            ].dropna()

            if len(data_a) < 2 or len(data_b) < 2:
                st.warning(
                    "Each group must have at least 2 numeric observations."
                )
            else:
                t_stat, p_value = stats.ttest_ind(
                    data_a,
                    data_b,
                    equal_var=False
                )

                st.markdown("### Test Results")

                c1, c2 = st.columns(2)
                c1.metric("T-Statistic", f"{t_stat:.4f}")
                c2.metric("P-Value", f"{p_value:.4f}")

                st.markdown("### Hypotheses")
                st.write("H₀: The two groups have equal mean values.")
                st.write("H₁: The two groups have different mean values.")

                if p_value < 0.05:
                    st.success(
                        "Significant difference found. "
                        "Reject the null hypothesis (p < 0.05)."
                    )
                else:
                    st.info(
                        "No statistically significant difference found. "
                        "Fail to reject the null hypothesis (p ≥ 0.05)."
                    )

                # Group comparison
                comparison = pd.DataFrame({
                    "Group": [str(group_a), str(group_b)],
                    "Mean": [data_a.mean(), data_b.mean()],
                    "Count": [len(data_a), len(data_b)]
                })

                st.subheader("Group Comparison")
                st.dataframe(comparison, use_container_width=True)

                # Visual comparison
                compare_df = df[
                    df[group_column].isin([group_a, group_b])
                ]

                fig = px.box(
                    compare_df,
                    x=group_column,
                    y=metric_column,
                    points="all",
                    title=f"{metric_column} Comparison"
                )

                st.plotly_chart(fig, use_container_width=True)
