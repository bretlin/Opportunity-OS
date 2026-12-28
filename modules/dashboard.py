
import streamlit as st
import pandas as pd
from datetime import date

from modules.database import (
    create_database,
    get_applications_with_followups
)

from modules.gemini_client import ask_gemini


def dashboard():

    create_database()

    st.title("Opportunity OS Dashboard")

    st.write(
        "Your internship application overview."
    )

    applications = get_applications_with_followups()

    if not applications:

        st.info(
            "No applications available. Start by adding an application."
        )

        return

    df = pd.DataFrame(
        applications,
        columns=[
            "Company",
            "Role",
            "Status",
            "Application URL",
            "Application Date",
            "Follow-up Date"
        ]
    )

    # Main Statistics

    total = len(df)

    applied = len(df[df["Status"] == "Applied"])

    interviews = len(df[df["Status"] == "Interview"])

    selected = len(df[df["Status"] == "Selected"])

    rejected = len(df[df["Status"] == "Rejected"])

    success_rate = (
        selected / total * 100
        if total > 0 else 0
    )

    st.divider()

    # Main Metrics

    st.subheader("Application Statistics")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Applications", total)
    col2.metric("Applied", applied)
    col3.metric("Interviews", interviews)

    col4, col5, col6 = st.columns(3)

    col4.metric("Selected", selected)
    col5.metric("Rejected", rejected)

    col6.metric(
        "Selection Rate",
        f"{success_rate:.1f}%"
    )

    st.divider()

    # Application Status Chart

    st.subheader("Application Status Overview")

    status_counts = df["Status"].value_counts()

    st.bar_chart(status_counts)

    st.divider()

    # Follow-up Alerts

    st.subheader("Follow-up Alerts")

    today = date.today().isoformat()

    active_applications = df[
        ~df["Status"].isin(["Selected", "Rejected"])
    ]

    followups = active_applications[
        active_applications["Follow-up Date"].fillna("").astype(str) != ""
    ].copy()

    overdue = followups[
        followups["Follow-up Date"] < today
    ]

    due_today = followups[
        followups["Follow-up Date"] == today
    ]

    upcoming = followups[
        followups["Follow-up Date"] > today
    ]

    alert1, alert2, alert3 = st.columns(3)

    alert1.metric("Overdue", len(overdue))
    alert2.metric("Due Today", len(due_today))
    alert3.metric("Upcoming", len(upcoming))

    if not overdue.empty:

        st.warning("You have overdue follow-ups!")

        st.dataframe(
            overdue[
                ["Company", "Role", "Follow-up Date", "Status"]
            ],
            use_container_width=True,
            hide_index=True
        )

    if not due_today.empty:

        st.info("These follow-ups are due today.")

        st.dataframe(
            due_today[
                ["Company", "Role", "Follow-up Date", "Status"]
            ],
            use_container_width=True,
            hide_index=True
        )

    if not upcoming.empty:

        with st.expander("View Upcoming Follow-ups"):

            st.dataframe(
                upcoming[
                    ["Company", "Role", "Follow-up Date", "Status"]
                ],
                use_container_width=True,
                hide_index=True
            )

    if overdue.empty and due_today.empty:

        st.success("No overdue or due-today follow-ups!")

    st.divider()

    # Smart Application Insights

    st.subheader("Smart Application Insights")

    active_count = len(
        df[~df["Status"].isin(["Selected", "Rejected"])]
    )

    response_count = applied

    most_common_status = (
        df["Status"].value_counts().idxmax()
    )

    insight1, insight2, insight3 = st.columns(3)

    insight1.metric(
        "Active Applications",
        active_count
    )

    insight2.metric(
        "Awaiting Response",
        response_count
    )

    insight3.metric(
        "Most Common Status",
        most_common_status
    )

    if interviews > 0:

        st.info(
            f"You have {interviews} application(s) progressing to the interview stage!"
        )

    if selected > 0:

        st.success(
            f"Congratulations! You have {selected} selection(s)."
        )

    st.divider()

    # AI Career Insights

    st.subheader("AI-Powered Career Insights")

    st.write(
        "Get personalized career suggestions based on your application progress."
    )

    if st.button("Generate AI Career Insights"):

        prompt = f"""
        Act as an AI career coach.

        Analyze the following internship application statistics.

        Total Applications: {total}
        Applied: {applied}
        Interviews: {interviews}
        Selected: {selected}
        Rejected: {rejected}
        Active Applications: {active_count}
        Selection Rate: {success_rate:.1f}%

        Provide:

        1. Analysis of my application progress.
        2. Strengths and weaknesses.
        3. Suggestions to improve my internship search.
        4. Skills I should improve.
        5. A practical 7-day action plan.

        Give beginner-friendly and actionable advice.
        Do not invent application outcomes or company feedback.
        """

        try:

            with st.spinner("Gemini is analyzing your progress..."):

                feedback = ask_gemini(prompt)

            st.markdown("### Gemini Career Recommendations")

            st.write(feedback)

        except Exception as e:

            st.error(
                f"Unable to generate AI insights: {e}"
            )

    st.divider()

    # Application Timeline

    st.subheader("Application Timeline")

    timeline_df = df.copy()

    timeline_df["Application Date"] = pd.to_datetime(
        timeline_df["Application Date"],
        errors="coerce"
    )

    timeline_df = timeline_df.dropna(
        subset=["Application Date"]
    )

    if not timeline_df.empty:

        timeline = (
            timeline_df
            .groupby("Application Date")
            .size()
            .reset_index(name="Applications")
        )

        st.line_chart(
            timeline,
            x="Application Date",
            y="Applications"
        )

    else:

        st.info("No application date data available yet.")

    st.divider()

    # Recent Applications

    st.subheader("Your Applications")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )
