import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Netflix Data Preprocessing",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Netflix Data Collection & Preprocessing")
st.write("Clean, analyze and preprocess the Netflix dataset.")

uploaded_file = st.file_uploader(
    "Upload Netflix CSV Dataset",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    try:
        df = pd.read_csv("netflix_titles_cleaned.csv")
        st.info("Default Netflix dataset loaded.")
    except FileNotFoundError:
        st.warning("Upload a CSV dataset to get started.")
        st.stop()

st.subheader("📊 Original Dataset")

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", df.shape[0])
col2.metric("Total Columns", df.shape[1])
col3.metric("Duplicate Rows", int(df.duplicated().sum()))

st.dataframe(df.head(10), use_container_width=True)

st.subheader("🔍 Missing Values")

missing_values = df.isnull().sum()

missing_df = pd.DataFrame({
    "Column": missing_values.index,
    "Missing Values": missing_values.values
})

st.dataframe(missing_df, use_container_width=True)

st.subheader("🧹 Data Cleaning")

clean_df = df.copy()

# Remove duplicate rows
clean_df = clean_df.drop_duplicates()

# Handle missing values
for column in clean_df.columns:

    if clean_df[column].dtype == "object":
        clean_df[column] = clean_df[column].fillna("Unknown")

    else:
        clean_df[column] = clean_df[column].fillna(
            clean_df[column].median()
        )

# Convert date_added into datetime
if "date_added" in clean_df.columns:
    clean_df["date_added"] = pd.to_datetime(
        clean_df["date_added"],
        errors="coerce"
    )

# Feature Engineering
if "title" in clean_df.columns:
    clean_df["title_length"] = clean_df["title"].astype(str).str.len()

if "description" in clean_df.columns:
    clean_df["description_length"] = (
        clean_df["description"].astype(str).str.len()
    )

if "duration" in clean_df.columns:
    clean_df["duration_value"] = (
        clean_df["duration"]
        .astype(str)
        .str.extract(r"(\d+)")[0]
    )

    clean_df["duration_value"] = pd.to_numeric(
        clean_df["duration_value"],
        errors="coerce"
    )

st.success("Dataset preprocessing completed successfully!")

st.subheader("✨ Cleaned Dataset")

col1, col2, col3 = st.columns(3)

col1.metric("Cleaned Records", clean_df.shape[0])
col2.metric("Cleaned Columns", clean_df.shape[1])
col3.metric("Remaining Missing Values", int(clean_df.isnull().sum().sum()))

st.dataframe(clean_df.head(10), use_container_width=True)

st.subheader("📈 Dataset Summary")

st.write(clean_df.describe(include="all"))

st.subheader("📥 Download Cleaned Dataset")

csv_data = clean_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Cleaned CSV",
    data=csv_data,
    file_name="netflix_cleaned_dataset.csv",
    mime="text/csv"
)

st.subheader("📋 Preprocessing Steps")

st.write("""
- Duplicate records removed
- Missing values handled
- Date data type converted
- Title length feature created
- Description length feature created
- Duration value extracted
- Cleaned dataset generated
""")

st.caption("Developed using Python, Pandas and Streamlit")0
