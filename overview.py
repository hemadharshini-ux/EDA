
import streamlit as st
import pandas as pd


def show_overview(df):

    st.header("Dataset Overview")

    rows = df.shape[0]
    columns = df.shape[1]
    missing = int(df.isnull().sum().sum())
    duplicates = int(df.duplicated().sum())

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Rows", rows)
    col2.metric("Total Columns", columns)
    col3.metric("Missing Values", missing)
    col4.metric("Duplicate Rows", duplicates)

    # Dataset preview
    st.subheader("Dataset Preview")
    st.dataframe(df.head(10), use_container_width=True)

    # Column information
    st.subheader("Column Information")

    info = pd.DataFrame({
        "Column Name": df.columns,
        "Data Type": df.dtypes.astype(str).values,
        "Non-Null Values": df.notnull().sum().values,
        "Missing Values": df.isnull().sum().values,
        "Unique Values": df.nunique().values
    })

    st.dataframe(info, use_container_width=True)

    # Questions
    st.subheader("Meaningful Questions")

    questions = [
        "What is the average value of numerical variables?",
        "Which category has the highest count?",
        "Are any values missing from the dataset?",
        "Are duplicate records present?",
        "Which variables have a strong correlation?",
        "Are there unusual values or outliers?",
        "What trends and patterns can be identified?"
    ]

    for question in questions:
        st.markdown(f"- {question}")

    # Automatic data type summary
    st.subheader("Data Structure")

    numeric_count = len(df.select_dtypes(include="number").columns)
    categorical_count = len(df.select_dtypes(exclude="number").columns)

    c1, c2 = st.columns(2)
    c1.metric("Numerical Columns", numeric_count)
    c2.metric("Categorical Columns", categorical_count)
