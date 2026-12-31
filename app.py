
import streamlit as st
import pandas as pd
from pathlib import Path

from filters import show_filters
from charts import show_charts


st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="📊",
    layout="wide"
)


NAVY = "#0B1F3A"
CARD_NAVY = "#17365D"

st.markdown("""
<style>

.stApp {
    background-color: #0B1F3A;
    color: #FFFFFF;
}

[data-testid="stHeader"],
[data-testid="stMain"] {
    background-color: #0B1F3A;
}

h1, h2, h3 {
    color: #FFFFFF !important;
}

p, label, .stMarkdown {
    color: #FFFFFF;
}

[data-testid="stSidebar"] {
    background-color: #102A48;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

.kpi-card {
    padding: 22px 18px;
    border-radius: 12px;
    min-height: 115px;
    margin-bottom: 12px;
    border: 1px solid #315477;
}

.kpi-navy {
    background-color: #17365D;
    color: #FFFFFF;
}

.kpi-white {
    background-color: #FFFFFF;
    color: #0B1F3A;
}

.kpi-label {
    font-size: 15px;
    font-weight: 600;
    margin-bottom: 12px;
}

.kpi-value {
    font-size: 30px;
    font-weight: 700;
}

.kpi-navy .kpi-label,
.kpi-navy .kpi-value {
    color: #FFFFFF;
}

.kpi-white .kpi-label,
.kpi-white .kpi-value {
    color: #0B1F3A;
}

[data-testid="stDataFrame"] {
    background-color: #FFFFFF;
    border-radius: 10px;
}

.stButton button {
    background-color: #FFFFFF !important;
    color: #0B1F3A !important;
    border: 2px solid #FFFFFF !important;
    font-weight: 700 !important;
    border-radius: 8px !important;
}

.stButton button p {
    color: #0B1F3A !important;
}

.stButton button:hover {
    background-color: #60A5FA !important;
    border-color: #60A5FA !important;
}

.stButton button:hover p {
    color: #0B1F3A !important;
}

hr {
    border-color: #315477;
}

[data-testid="stPyplot"] {
    background-color: #FFFFFF;
    padding: 10px;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():

    data_folder = Path(__file__).parent / "data"

    cleaned_file = data_folder / "cleaned_student_data.csv"
    original_file = data_folder / "StudentPerformanceFactors.csv"

    if cleaned_file.exists():
        file_path = cleaned_file

    elif original_file.exists():
        file_path = original_file

    else:
        raise FileNotFoundError(
            "Dataset not found inside the data folder."
        )

    return pd.read_csv(file_path)


df = load_data()


df["Exam_Score"] = pd.to_numeric(
    df["Exam_Score"],
    errors="coerce"
)

df["Hours_Studied"] = pd.to_numeric(
    df["Hours_Studied"],
    errors="coerce"
)

df["Attendance"] = pd.to_numeric(
    df["Attendance"],
    errors="coerce"
)

df = df.dropna(subset=["Exam_Score"])


st.title("📊 Student Performance Dashboard")

st.subheader("Student Academic Performance Analysis")

st.markdown("---")


filtered_df = show_filters(df)


st.header("📈 Performance Overview")

total_students = len(filtered_df)

if total_students > 0:

    average_score = filtered_df["Exam_Score"].mean()

    highest_score = filtered_df["Exam_Score"].max()

    average_attendance = filtered_df["Attendance"].mean()

else:

    average_score = 0
    highest_score = 0
    average_attendance = 0


col1, col2, col3, col4 = st.columns(4)

kpi_cards = [
    ("Total Students", f"{total_students:,}", "navy"),
    ("Average Exam Score", f"{average_score:.2f}", "white"),
    ("Highest Exam Score", f"{highest_score:.0f}", "white"),
    ("Average Attendance", f"{average_attendance:.2f}%", "navy")
]

for col, (label, value, theme) in zip(
    [col1, col2, col3, col4],
    kpi_cards
):

    col.markdown(
        f"""
        <div class="kpi-card kpi-{theme}">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


st.markdown("---")

st.header("📋 Student Records")

st.write(
    f"Showing {total_students} student records"
)

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=False
)


st.markdown("---")

show_charts(filtered_df)


st.markdown("---")

st.caption(
    "Student Performance Dashboard | Academic Data Analysis"
)
