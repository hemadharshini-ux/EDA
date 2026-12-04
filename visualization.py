
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px


def show_visualization(df):

    st.header("📈 Data Visualization")
    st.write("Explore your dataset using interactive charts.")

    numeric_cols = df.select_dtypes(include=np.number).columns.tolist()
    categorical_cols = df.select_dtypes(
        exclude=np.number
    ).columns.tolist()

    chart_type = st.selectbox(
        "Choose Visualization Type",
        [
            "Bar Chart",
            "Pie Chart",
            "Histogram",
            "Box Plot",
            "Scatter Plot",
            "Line Chart",
            "Correlation Heatmap"
        ]
    )

    # ---------------- BAR CHART ----------------
    if chart_type == "Bar Chart":

        column = st.selectbox(
            "Select Column",
            df.columns,
            key="bar_column"
        )

        counts = df[column].astype(str).value_counts().head(20)

        fig = px.bar(
            x=counts.index,
            y=counts.values,
            title=f"Count of {column}",
            labels={"x": column, "y": "Count"}
        )

        st.plotly_chart(fig, use_container_width=True)

    # ---------------- PIE CHART ----------------
    elif chart_type == "Pie Chart":

        column = st.selectbox(
            "Select Column",
            df.columns,
            key="pie_column"
        )

        counts = df[column].astype(str).value_counts().head(15)

        fig = px.pie(
            names=counts.index,
            values=counts.values,
            title=f"Distribution of {column}"
        )

        st.plotly_chart(fig, use_container_width=True)

    # ---------------- HISTOGRAM ----------------
    elif chart_type == "Histogram":

        if numeric_cols:

            column = st.selectbox(
                "Select Numerical Column",
                numeric_cols,
                key="hist_column"
            )

            fig = px.histogram(
                df,
                x=column,
                marginal="box",
                title=f"Distribution of {column}"
            )

            st.plotly_chart(fig, use_container_width=True)

        else:
            st.warning("No numerical columns found.")

    # ---------------- BOX PLOT ----------------
    elif chart_type == "Box Plot":

        if numeric_cols:

            column = st.selectbox(
                "Select Numerical Column",
                numeric_cols,
                key="box_column"
            )

            fig = px.box(
                df,
                y=column,
                points="outliers",
                title=f"Box Plot of {column}"
            )

            st.plotly_chart(fig, use_container_width=True)

        else:
            st.warning("No numerical columns found.")

    # ---------------- SCATTER PLOT ----------------
    elif chart_type == "Scatter Plot":

        if len(numeric_cols) >= 2:

            x_column = st.selectbox(
                "Select X Axis",
                numeric_cols,
                key="scatter_x"
            )

            y_column = st.selectbox(
                "Select Y Axis",
                numeric_cols,
                key="scatter_y"
            )

            color_column = st.selectbox(
                "Color Category",
                ["None"] + categorical_cols,
                key="scatter_color"
            )

            fig = px.scatter(
                df,
                x=x_column,
                y=y_column,
                color=None if color_column == "None" else color_column,
                title=f"{x_column} vs {y_column}"
            )

            st.plotly_chart(fig, use_container_width=True)

        else:
            st.warning("At least 2 numerical columns are required.")

    # ---------------- LINE CHART ----------------
    elif chart_type == "Line Chart":

        if numeric_cols:

            x_column = st.selectbox(
                "Select X Axis",
                df.columns,
                key="line_x"
            )

            y_column = st.selectbox(
                "Select Y Axis",
                numeric_cols,
                key="line_y"
            )

            fig = px.line(
                df,
                x=x_column,
                y=y_column,
                markers=True,
                title=f"{y_column} Trend"
            )

            st.plotly_chart(fig, use_container_width=True)

        else:
            st.warning("No numerical columns found.")

    # ---------------- CORRELATION HEATMAP ----------------
    elif chart_type == "Correlation Heatmap":

        if len(numeric_cols) >= 2:

            corr = df[numeric_cols].corr()

            fig = px.imshow(
                corr,
                text_auto=".2f",
                color_continuous_scale="RdBu_r",
                title="Correlation Heatmap",
                aspect="auto"
            )

            st.plotly_chart(fig, use_container_width=True)

            st.subheader("Correlation Values")
            st.dataframe(corr, use_container_width=True)

        else:
            st.warning("At least 2 numerical columns are required.")
