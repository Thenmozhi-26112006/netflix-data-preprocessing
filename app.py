import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Netflix Data Preprocessing",
    page_icon="🎬",
    layout="wide"
)

st.title("Netflix Data Preprocessing")
st.write("Data cleaning and preprocessing application")

uploaded_file = st.file_uploader(
    "Upload CSV Dataset",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    try:
        df = pd.read_csv("netflix_titles_cleaned.csv")
    except FileNotFoundError:
        st.warning("Please upload a CSV dataset.")
        st.stop()

st.subheader("Original Dataset")

st.write("Dataset Shape:", df.shape)

st.dataframe(df.head(10), use_container_width=True)

st.subheader("Missing Values")

missing = pd.DataFrame({
    "Column": df.columns,
    "Missing Values": df.isnull().sum().values
})

st.dataframe(missing, use_container_width=True)

st.subheader("Data Cleaning")

clean_df = df.copy()

clean_df = clean_df.drop_duplicates()

for col in clean_df.columns:
    if clean_df[col].dtype == "object":
        clean_df[col] = clean_df[col].fillna("Unknown")
    else:
        clean_df[col] = clean_df[col].fillna(0)

if "date_added" in clean_df.columns:
    clean_df["date_added"] = pd.to_datetime(
        clean_df["date_added"],
        errors="coerce"
    )

if "title" in clean_df.columns:
    clean_df["title_length"] = (
        clean_df["title"].astype(str).str.len()
    )

if "description" in clean_df.columns:
    clean_df["description_length"] = (
        clean_df["description"].astype(str).str.len()
    )

if "duration" in clean_df.columns:
    clean_df["duration_value"] = (
        clean_df["duration"].astype(str).str.extract(r"(\d+)")[0]
    )

    clean_df["duration_value"] = pd.to_numeric(
        clean_df["duration_value"],
        errors="coerce"
    ).fillna(0)

st.success("Preprocessing completed successfully!")

st.subheader("Cleaned Dataset")

col1, col2, col3 = st.columns(3)

col1.metric("Total Rows", clean_df.shape[0])
col2.metric("Total Columns", clean_df.shape[1])
col3.metric("Duplicates", clean_df.duplicated().sum())

st.dataframe(clean_df.head(10), use_container_width=True)

st.subheader("Download Cleaned Dataset")

csv = clean_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download CSV",
    csv,
    "netflix_cleaned_dataset.csv",
    "text/csv"
)

st.caption("Developed using Python, Pandas and Streamlit")
