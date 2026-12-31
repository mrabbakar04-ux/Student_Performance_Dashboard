
import streamlit as st


def reset_filters(min_score, max_score, motivation_options):

    st.session_state.gender_filter = "All"
    st.session_state.motivation_filter = motivation_options.copy()
    st.session_state.score_range = (min_score, max_score)
    st.session_state.search_text = ""


def show_filters(df):

    min_score = int(df["Exam_Score"].min())
    max_score = int(df["Exam_Score"].max())

    gender_options = ["All"] + sorted(
        df["Gender"].dropna().unique().tolist()
    )

    motivation_options = sorted(
        df["Motivation_Level"].dropna().unique().tolist()
    )

    if "gender_filter" not in st.session_state:
        st.session_state.gender_filter = "All"

    if "motivation_filter" not in st.session_state:
        st.session_state.motivation_filter = motivation_options.copy()

    if (
        "score_range" not in st.session_state
        or not isinstance(st.session_state.score_range, (tuple, list))
        or len(st.session_state.score_range) != 2
    ):
        st.session_state.score_range = (min_score, max_score)

    if "search_text" not in st.session_state:
        st.session_state.search_text = ""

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
        args=(min_score, max_score, motivation_options),
        use_container_width=True
    )

    filtered_df = df.copy()

    if gender != "All":
        filtered_df = filtered_df[
            filtered_df["Gender"] == gender
        ]

    filtered_df = filtered_df[
        filtered_df["Motivation_Level"].isin(motivation)
    ]

    filtered_df = filtered_df[
        (filtered_df["Exam_Score"] >= score_min) &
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

    return filtered_df
