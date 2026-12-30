
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# NAVY BLUE & WHITE THEME
# ==========================================

NAVY = "#0B1F3A"
CARD_NAVY = "#17365D"
WHITE = "#FFFFFF"
LIGHT_BLUE = "#DCEBFA"
BLUE = "#2563A6"

st.markdown("""
<style>

/* MAIN BACKGROUND */

.stApp {
    background-color: #0B1F3A;
    color: #FFFFFF;
}

/* MAIN CONTENT */

[data-testid="stHeader"] {
    background-color: #0B1F3A;
}

[data-testid="stMain"] {
    background-color: #0B1F3A;
}

/* HEADINGS */

h1, h2, h3 {
    color: #FFFFFF !important;
}

p, label, .stMarkdown {
    color: #FFFFFF;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background-color: #102A48;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

/* KPI CARDS */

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

/* DATAFRAME */

[data-testid="stDataFrame"] {
    background-color: #FFFFFF;
    border-radius: 10px;
}

/* INPUT FIELDS */

.stSelectbox div[data-baseweb="select"],
.stMultiSelect div[data-baseweb="select"],
.stTextInput input {
    border-radius: 7px;
}

/* RESET BUTTON */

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
    color: #0B1F3A !important;
    border-color: #60A5FA !important;
}

.stButton button:hover p {
    color: #0B1F3A !important;
}

/* DIVIDER */

hr {
    border-color: #315477;
}

/* CHART CONTAINERS */

[data-testid="stImage"],
[data-testid="stPyplot"] {
    background-color: #FFFFFF;
    padding: 10px;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# CHART STYLE
# ==========================================

sns.set_theme(
    style="whitegrid",
    palette=["#17365D", "#2563A6", "#6096BA", "#8FB8DE"]
)

def style_chart(fig, ax):

    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#F8FAFC")

    ax.title.set_color("#0B1F3A")
    ax.title.set_fontweight("bold")

    ax.xaxis.label.set_color("#17365D")
    ax.yaxis.label.set_color("#17365D")

    ax.tick_params(colors="#17365D")

    ax.grid(
        True,
        color="#DCE5EF",
        alpha=0.8
    )

    for spine in ax.spines.values():
        spine.set_color("#DCE5EF")

    fig.tight_layout()


# ==========================================
# LOAD DATA
# ==========================================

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


# ==========================================
# DATA PREPARATION
# ==========================================

df["Exam_Score"] = pd.to_numeric(
    df["Exam_Score"], errors="coerce"
)

df = df.dropna(subset=["Exam_Score"])

min_score = int(df["Exam_Score"].min())
max_score = int(df["Exam_Score"].max())

gender_options = ["All"] + sorted(
    df["Gender"].dropna().unique().tolist()
)

motivation_options = sorted(
    df["Motivation_Level"].dropna().unique().tolist()
)


# ==========================================
# RESET FILTERS
# ==========================================

def reset_filters():

    st.session_state.gender_filter = "All"

    st.session_state.motivation_filter = motivation_options.copy()

    st.session_state.score_range = (
        min_score,
        max_score
    )

    st.session_state.search_text = ""


# ==========================================
# SESSION STATE INITIALIZATION
# ==========================================

if "gender_filter" not in st.session_state:
    st.session_state.gender_filter = "All"

if "motivation_filter" not in st.session_state:
    st.session_state.motivation_filter = motivation_options.copy()

if (
    "score_range" not in st.session_state
    or not isinstance(st.session_state.score_range, (tuple, list))
    or len(st.session_state.score_range) != 2
):

    st.session_state.score_range = (
        min_score,
        max_score
    )

if "search_text" not in st.session_state:
    st.session_state.search_text = ""


# ==========================================
# DASHBOARD HEADER
# ==========================================

st.title("📊 Student Performance Dashboard")

st.subheader("Student Academic Performance Analysis")

st.markdown("---")


# ==========================================
# SIDEBAR FILTERS
# ==========================================

st.sidebar.title("Dashboard Filters")

st.sidebar.markdown("Filter Student Records")

gender = st.sidebar.selectbox(
    "Select Gender",
    gender_options,
    key="gender_filter"
)

motivation = st.sidebar.multiselect(
    "Motivation Level",
    motivation_options,
    key="motivation_filter"
)

score_min, score_max = st.sidebar.slider(
    "Exam Score Range",
    min_value=min_score,
    max_value=max_score,
    key="score_range"
)

search = st.sidebar.text_input(
    "Search Student Records",
    key="search_text"
)

st.sidebar.markdown("---")

st.sidebar.button(
    "🔄 Reset Filters",
    on_click=reset_filters,
    use_container_width=True
)


# ==========================================
# APPLY FILTERS
# ==========================================

filtered_df = df.copy()

if gender != "All":

    filtered_df = filtered_df[
        filtered_df["Gender"] == gender
    ]

filtered_df = filtered_df[
    filtered_df["Motivation_Level"].isin(motivation)
]

filtered_df = filtered_df[
    (filtered_df["Exam_Score"] >= score_min)
    &
    (filtered_df["Exam_Score"] <= score_max)
]

if search:

    search_mask = filtered_df.astype(str).apply(
        lambda column: column.str.contains(
            search,
            case=False,
            na=False
        )
    ).any(axis=1)

    filtered_df = filtered_df[search_mask]


# ==========================================
# PERFORMANCE OVERVIEW
# ==========================================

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


# ==========================================
# FOUR CUSTOM KPI CARDS
# ==========================================

col1, col2, col3, col4 = st.columns(4)

kpi_cards = [
    (
        "Total Students",
        f"{total_students:,}",
        "navy"
    ),
    (
        "Average Exam Score",
        f"{average_score:.2f}",
        "white"
    ),
    (
        "Highest Exam Score",
        f"{highest_score:.0f}",
        "white"
    ),
    (
        "Average Attendance",
        f"{average_attendance:.2f}%",
        "navy"
    )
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


# ==========================================
# STUDENT RECORDS TABLE
# ==========================================

st.header("📋 Student Records")

st.write(
    f"Showing {total_students} student records"
)

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

st.markdown("---")


# ==========================================
# STUDENT PERFORMANCE ANALYSIS
# MATPLOTLIB + SEABORN
# ==========================================

st.header("📊 Student Performance Analysis")

if total_students == 0:

    st.warning(
        "No student records found. Please change your filters."
    )

else:

    # --------------------------------------
    # CHART 1: EXAM SCORE DISTRIBUTION
    # --------------------------------------

    st.subheader("1. Distribution of Exam Scores")

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.histplot(
        data=filtered_df,
        x="Exam_Score",
        bins=20,
        kde=True,
        color="#17365D",
        ax=ax
    )

    ax.set_title("Distribution of Exam Scores")
    ax.set_xlabel("Exam Score")
    ax.set_ylabel("Number of Students")

    style_chart(fig, ax)

    st.pyplot(fig)
    plt.close(fig)


    # --------------------------------------
    # CHART 2: STUDY HOURS VS EXAM SCORE
    # --------------------------------------

    st.subheader("2. Study Hours vs Exam Score")

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.scatterplot(
        data=filtered_df,
        x="Hours_Studied",
        y="Exam_Score",
        color="#2563A6",
        ax=ax
    )

    ax.set_title("Study Hours vs Exam Score")

    style_chart(fig, ax)

    st.pyplot(fig)
    plt.close(fig)


    # --------------------------------------
    # CHART 3: ATTENDANCE VS EXAM SCORE
    # --------------------------------------

    st.subheader("3. Attendance vs Exam Score")

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.scatterplot(
        data=filtered_df,
        x="Attendance",
        y="Exam_Score",
        color="#17365D",
        ax=ax
    )

    ax.set_title("Attendance vs Exam Score")

    style_chart(fig, ax)

    st.pyplot(fig)
    plt.close(fig)


    # --------------------------------------
    # CHART 4: GENDER-WISE AVERAGE SCORE
    # --------------------------------------

    st.subheader("4. Average Exam Score by Gender")

    fig, ax = plt.subplots(figsize=(7, 5))

    sns.barplot(
        data=filtered_df,
        x="Gender",
        y="Exam_Score",
        color="#17365D",
        ax=ax
    )

    ax.set_title("Average Exam Score by Gender")

    style_chart(fig, ax)

    st.pyplot(fig)
    plt.close(fig)


    # --------------------------------------
    # CHART 5: MOTIVATION LEVEL
    # --------------------------------------

    st.subheader("5. Exam Score by Motivation Level")

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.barplot(
        data=filtered_df,
        x="Motivation_Level",
        y="Exam_Score",
        color="#2563A6",
        ax=ax
    )

    ax.set_title("Exam Score by Motivation Level")

    style_chart(fig, ax)

    st.pyplot(fig)
    plt.close(fig)


    # --------------------------------------
    # CHART 6: PARENTAL INVOLVEMENT
    # --------------------------------------

    st.subheader("6. Exam Score by Parental Involvement")

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.barplot(
        data=filtered_df,
        x="Parental_Involvement",
        y="Exam_Score",
        color="#17365D",
        ax=ax
    )

    ax.set_title("Exam Score by Parental Involvement")

    style_chart(fig, ax)

    st.pyplot(fig)
    plt.close(fig)


    # --------------------------------------
    # CHART 7: FAMILY INCOME
    # --------------------------------------

    st.subheader("7. Exam Score by Family Income")

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.barplot(
        data=filtered_df,
        x="Family_Income",
        y="Exam_Score",
        color="#2563A6",
        ax=ax
    )

    ax.set_title("Exam Score by Family Income")

    style_chart(fig, ax)

    st.pyplot(fig)
    plt.close(fig)


    # --------------------------------------
    # CHART 8: TEACHER QUALITY
    # --------------------------------------

    st.subheader("8. Exam Score by Teacher Quality")

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.barplot(
        data=filtered_df,
        x="Teacher_Quality",
        y="Exam_Score",
        color="#17365D",
        ax=ax
    )

    ax.set_title("Exam Score by Teacher Quality")

    style_chart(fig, ax)

    st.pyplot(fig)
    plt.close(fig)


    # --------------------------------------
    # CHART 9: PREVIOUS SCORES
    # --------------------------------------

    st.subheader("9. Previous Scores vs Exam Score")

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.scatterplot(
        data=filtered_df,
        x="Previous_Scores",
        y="Exam_Score",
        color="#2563A6",
        ax=ax
    )

    ax.set_title("Previous Scores vs Exam Score")

    style_chart(fig, ax)

    st.pyplot(fig)
    plt.close(fig)


    # --------------------------------------
    # CHART 10: CORRELATION HEATMAP
    # --------------------------------------

    st.subheader("10. Student Performance Correlation Heatmap")

    fig, ax = plt.subplots(figsize=(14, 9))

    sns.heatmap(
        filtered_df.corr(numeric_only=True),
        annot=True,
        cmap="Blues",
        fmt=".2f",
        ax=ax
    )

    ax.set_title("Student Performance Correlation Heatmap")

    fig.tight_layout()

    st.pyplot(fig)
    plt.close(fig)


# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.caption(
    "Student Performance Dashboard | Academic Data Analysis"
)
