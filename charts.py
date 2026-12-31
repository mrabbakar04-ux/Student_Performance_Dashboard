
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

NAVY = "#0B1F3A"
CARD_NAVY = "#17365D"

sns.set_theme(
    style="whitegrid",
    palette=["#17365D", "#2563A6", "#6096BA", "#8FB8DE"]
)


def style_chart(fig, ax):

    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#F8FAFC")

    ax.title.set_color(NAVY)
    ax.title.set_fontweight("bold")

    ax.xaxis.label.set_color(CARD_NAVY)
    ax.yaxis.label.set_color(CARD_NAVY)

    ax.tick_params(colors=CARD_NAVY)

    ax.grid(True, color="#DCE5EF", alpha=0.8)

    for spine in ax.spines.values():
        spine.set_color("#DCE5EF")

    fig.tight_layout()


def show_charts(filtered_df):

    st.header("📊 Student Performance Analysis")

    st.write(
        "Analysis using 10 different types of data visualizations."
    )

    if filtered_df.empty:
        st.warning(
            "No student records found. Please change your filters."
        )
        return

    # CHART 1: PIE CHART

    st.subheader("1. Pie Chart - Gender Distribution")

    gender_counts = filtered_df["Gender"].value_counts()

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.pie(
        gender_counts,
        labels=gender_counts.index,
        autopct="%1.1f%%",
        startangle=90,
        colors=["#17365D", "#6096BA", "#8FB8DE"],
        wedgeprops={"edgecolor": "white"}
    )

    ax.set_title(
        "Proportional Distribution of Students by Gender",
        color=NAVY,
        fontweight="bold"
    )

    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

    # CHART 2: HISTOGRAM

    st.subheader("2. Histogram - Exam Score Distribution")

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.histplot(
        data=filtered_df,
        x="Exam_Score",
        bins=20,
        kde=True,
        color="#17365D",
        ax=ax
    )

    ax.set_title("Frequency Distribution of Exam Scores")
    ax.set_xlabel("Exam Score")
    ax.set_ylabel("Frequency of Students")

    style_chart(fig, ax)
    st.pyplot(fig)
    plt.close(fig)

    # CHART 3: LINE CHART

    st.subheader("3. Line Chart - Study Hours Trend")

    line_data = (
        filtered_df.dropna(subset=["Hours_Studied"])
        .groupby("Hours_Studied")["Exam_Score"]
        .mean()
        .reset_index()
        .sort_values("Hours_Studied")
    )

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.plot(
        line_data["Hours_Studied"],
        line_data["Exam_Score"],
        marker="o",
        linewidth=2.5,
        color="#17365D"
    )

    ax.set_title("Average Exam Score by Study Hours")
    ax.set_xlabel("Study Hours")
    ax.set_ylabel("Average Exam Score")

    style_chart(fig, ax)
    st.pyplot(fig)
    plt.close(fig)

    # CHART 4: BAR CHART

    st.subheader("4. Bar Chart - Average Score by Gender")

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.barplot(
        data=filtered_df,
        x="Gender",
        y="Exam_Score",
        color="#2563A6",
        errorbar=None,
        ax=ax
    )

    ax.set_title("Comparison of Average Exam Scores by Gender")
    ax.set_xlabel("Gender")
    ax.set_ylabel("Average Exam Score")

    style_chart(fig, ax)
    st.pyplot(fig)
    plt.close(fig)

    # CHART 5: SCATTER PLOT

    st.subheader("5. Scatter Plot - Study Hours vs Exam Score")

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.scatterplot(
        data=filtered_df,
        x="Hours_Studied",
        y="Exam_Score",
        color="#2563A6",
        alpha=0.65,
        ax=ax
    )

    ax.set_title("Relationship Between Study Hours and Exam Score")
    ax.set_xlabel("Study Hours")
    ax.set_ylabel("Exam Score")

    style_chart(fig, ax)
    st.pyplot(fig)
    plt.close(fig)

    # CHART 6: BOX PLOT

    st.subheader("6. Box Plot - Exam Score Spread")

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.boxplot(
        data=filtered_df,
        x="Exam_Score",
        color="#6096BA",
        ax=ax
    )

    ax.set_title("Spread, Median and Outliers of Exam Scores")
    ax.set_xlabel("Exam Score")

    style_chart(fig, ax)
    st.pyplot(fig)
    plt.close(fig)

    # CHART 7: HEATMAP

    st.subheader("7. Heatmap - Correlation Matrix")

    numeric_data = filtered_df.select_dtypes(
        include="number"
    )

    correlation = numeric_data.corr()

    fig, ax = plt.subplots(figsize=(13, 8))

    sns.heatmap(
        correlation,
        annot=True,
        cmap="Blues",
        fmt=".2f",
        linewidths=0.5,
        ax=ax
    )

    ax.set_title("Correlation Matrix of Numerical Features")

    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

    # CHART 8: AREA CHART

    st.subheader("8. Area Chart - Cumulative Score Trend")

    area_data = (
        filtered_df.dropna(subset=["Hours_Studied"])
        .groupby("Hours_Studied")["Exam_Score"]
        .mean()
        .reset_index()
        .sort_values("Hours_Studied")
    )

    area_data["Cumulative_Average"] = (
        area_data["Exam_Score"].expanding().mean()
    )

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.plot(
        area_data["Hours_Studied"],
        area_data["Cumulative_Average"],
        color="#17365D",
        linewidth=2
    )

    ax.fill_between(
        area_data["Hours_Studied"],
        area_data["Cumulative_Average"],
        color="#6096BA",
        alpha=0.4
    )

    ax.set_title("Cumulative Average Score by Study Hours")
    ax.set_xlabel("Study Hours")
    ax.set_ylabel("Cumulative Average Exam Score")

    style_chart(fig, ax)
    st.pyplot(fig)
    plt.close(fig)

    # CHART 9: COUNT PLOT

    st.subheader("9. Count Plot - Motivation Level")

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.countplot(
        data=filtered_df,
        x="Motivation_Level",
        color="#2563A6",
        ax=ax
    )

    ax.set_title("Frequency of Students by Motivation Level")
    ax.set_xlabel("Motivation Level")
    ax.set_ylabel("Number of Students")

    style_chart(fig, ax)
    st.pyplot(fig)
    plt.close(fig)

    # CHART 10: VIOLIN PLOT

    st.subheader("10. Violin Plot - Exam Score Distribution")

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.violinplot(
        data=filtered_df,
        x="Gender",
        y="Exam_Score",
        color="#6096BA",
        inner="quartile",
        ax=ax
    )

    ax.set_title("Distribution and Density of Exam Scores by Gender")
    ax.set_xlabel("Gender")
    ax.set_ylabel("Exam Score")

    style_chart(fig, ax)
    st.pyplot(fig)
    plt.close(fig)
