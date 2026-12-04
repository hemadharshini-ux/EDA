
import streamlit as st
import pandas as pd
from pathlib import Path

from modules.overview import show_overview
from modules.visualization import show_visualization
from modules.data_quality import show_data_quality
from modules.statistics_analysis import show_statistics

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="EDA | Data Analysis",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).parent
DATASET_DIR = BASE_DIR / "datasets"

# ---------------- CSS ----------------
css_file = BASE_DIR / "assets" / "style.css"

if css_file.exists():
    st.markdown(
        f"<style>{css_file.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True
    )

# ---------------- HEADER ----------------
st.title("📊 EDA")
st.markdown("### Exploratory Data Analysis")
st.caption("Explore data • Discover patterns • Analyze statistics")

st.markdown("---")

# ---------------- SIDEBAR ----------------
st.sidebar.title("📊 EDA")
st.sidebar.write("Dataset Explorer")

datasets = {
    "Employee Dataset": "employee_data.csv",
    "Student Performance": "student_performance.csv",
    "Sales Dataset": "sales_data.csv"
}

selected_dataset = st.sidebar.selectbox(
    "Select a Dataset",
    list(datasets.keys())
)

uploaded_file = st.sidebar.file_uploader(
    "Upload your own CSV file",
    type=["csv"]
)

# ---------------- DATA LOADING ----------------
if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
        dataset_name = uploaded_file.name
    except Exception as e:
        st.error(f"Unable to load file: {e}")
        st.stop()
else:
    dataset_path = DATASET_DIR / datasets[selected_dataset]

    try:
        df = pd.read_csv(dataset_path)
        dataset_name = selected_dataset
    except Exception as e:
        st.error(f"Dataset loading error: {e}")
        st.stop()

if df.empty:
    st.warning("The selected dataset is empty.")
    st.stop()

df.columns = df.columns.astype(str)

# ---------------- SIDEBAR INFORMATION ----------------
st.sidebar.markdown("---")
st.sidebar.subheader("Dataset Information")
st.sidebar.write(f"**Dataset:** {dataset_name}")
st.sidebar.write(f"**Rows:** {df.shape[0]}")
st.sidebar.write(f"**Columns:** {df.shape[1]}")

# ---------------- DATASET STATUS ----------------
st.info(
    f"Currently analyzing: {dataset_name} "
    f"({df.shape[0]} rows × {df.shape[1]} columns)"
)

# ---------------- NAVIGATION ----------------
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🏠 Overview",
    "📋 Data Explorer",
    "📈 Visualization",
    "🧹 Data Quality",
    "🧪 Statistics"
])

# ---------------- OVERVIEW ----------------
with tab1:
    show_overview(df)

# ---------------- DATA EXPLORER ----------------
with tab2:
    st.header("📋 Data Explorer")
    st.dataframe(df, use_container_width=True)

    selected_col = st.selectbox(
        "Inspect a Column",
        df.columns,
        key="inspect_col"
    )

    st.write("**Data Type:**", df[selected_col].dtype)
    st.write("**Missing Values:**", df[selected_col].isnull().sum())
    st.write("**Unique Values:**", df[selected_col].nunique())

    if pd.api.types.is_numeric_dtype(df[selected_col]):
        st.subheader("Numerical Summary")
        st.write(df[selected_col].describe())
    else:
        st.subheader("Category Distribution")
        st.write(df[selected_col].value_counts())

# ---------------- VISUALIZATION ----------------
with tab3:
    show_visualization(df)

# ---------------- DATA QUALITY ----------------
with tab4:
    show_data_quality(df)

# ---------------- STATISTICS ----------------
with tab5:
    show_statistics(df)

# ---------------- REPORT DOWNLOAD ----------------
st.markdown("---")
st.header("📥 Download Analysis")

numeric_df = df.select_dtypes(include="number")

report = f"""
EDA - EXPLORATORY DATA ANALYSIS REPORT

Dataset: {dataset_name}
Rows: {df.shape[0]}
Columns: {df.shape[1]}
Missing Values: {df.isnull().sum().sum()}
Duplicate Rows: {df.duplicated().sum()}

COLUMN TYPES
{df.dtypes.to_string()}

MISSING VALUES
{df.isnull().sum().to_string()}

DESCRIPTIVE STATISTICS
{numeric_df.describe().to_string() if not numeric_df.empty else "No numerical columns"}

CORRELATION
{numeric_df.corr().to_string() if len(numeric_df.columns) >= 2 else "Not enough numerical columns"}
"""

st.download_button(
    "⬇️ Download EDA Report",
    report,
    file_name="EDA_Report.txt",
    mime="text/plain"
)

st.download_button(
    "⬇️ Download Dataset",
    df.to_csv(index=False),
    file_name="Analyzed_Dataset.csv",
    mime="text/csv"
)

st.markdown("---")
st.caption("EDA | Exploratory Data Analysis Tool")
