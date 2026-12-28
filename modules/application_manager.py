
import streamlit as st
import pandas as pd
from datetime import date

from modules.database import (
    create_database,
    add_application,
    get_applications_with_followups,
    delete_application,
    update_application
)

from modules.gemini_client import ask_gemini


def application_manager():

    create_database()

    st.title("Application Manager")
    st.write("Track and manage your internship applications.")

    st.divider()

    # Add New Application

    st.subheader("Add New Application")

    company = st.text_input(
        "Company Name",
        key="manual_company"
    )

    role = st.text_input(
        "Job Role",
        key="manual_role"
    )

    status = st.selectbox(
        "Application Status",
        [
            "Saved",
            "Applied",
            "Under Review",
            "Interview",
            "Selected",
            "Rejected"
        ],
        key="manual_status"
    )

    follow_up_date = st.date_input(
        "Follow-up Date",
        value=None,
        key="manual_follow_up_date"
    )

    if st.button("Add Application"):

        if company.strip() and role.strip():

            saved = add_application(
                company.strip(),
                role.strip(),
                status,
                follow_up_date=(
                    follow_up_date.isoformat()
                    if follow_up_date else ""
                )
            )

            if saved:
                st.success("Application saved successfully!")
            else:
                st.warning("This application already exists!")

            st.rerun()

        else:
            st.warning(
                "Please enter company name and job role."
            )

    st.divider()

    # Display Applications

    st.subheader("Your Applications")

    applications = get_applications_with_followups()

    if applications:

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

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.metric(
            "Total Applications",
            len(applications)
        )

        st.divider()

        # Application Status Summary

        st.subheader("Application Status Summary")

        status_counts = df["Status"].value_counts()

        st.bar_chart(status_counts)

        st.divider()

        # Follow-up Reminders

        st.subheader("Follow-up Reminders")

        today = date.today().isoformat()

        reminders = df[
            (df["Follow-up Date"].fillna("").astype(str) != "") &
            (df["Follow-up Date"] <= today) &
            (~df["Status"].isin(["Selected", "Rejected"]))
        ]

        if not reminders.empty:

            st.warning("You have applications to follow up!")

            st.dataframe(
                reminders[
                    ["Company", "Role", "Follow-up Date", "Status"]
                ],
                use_container_width=True,
                hide_index=True
            )

        else:

            st.success("No pending follow-ups today!")

        st.divider()

        # Application Links

        st.subheader("Application Links")

        for index, app in enumerate(applications):

            if app[3] and app[3].startswith("https://"):

                st.markdown(
                    f"**{app[0]} - {app[1]}**"
                )

                st.link_button(
                    "Open Application",
                    app[3],
                    key=f"application_link_{index}"
                )

        st.divider()

        # AI Follow-up Message Generator

        st.subheader("AI Follow-up Message Generator")

        st.write(
            "Generate professional follow-up messages "
            "for your internship applications using Gemini AI."
        )

        active_indices = [
            i for i, app in enumerate(applications)
            if app[2] not in ["Selected", "Rejected"]
        ]

        if active_indices:

            selected_index = st.selectbox(
                "Select Internship Application",
                active_indices,
                format_func=lambda i: (
                    f"{applications[i][0]} - {applications[i][1]}"
                ),
                key="followup_application"
            )

            message_type = st.selectbox(
                "Choose Message Type",
                [
                    "Follow-up Email",
                    "LinkedIn Message"
                ],
                key="followup_message_type"
            )

            if st.button("Generate Follow-up Message"):

                selected_app = applications[selected_index]

                prompt = f"""
                Act as a professional career communication assistant.

                Generate a polite and professional {message_type}.

                Company: {selected_app[0]}
                Job Role: {selected_app[1]}
                Application Status: {selected_app[2]}
                Application Date: {selected_app[4]}

                Requirements:
                - Express continued interest in the internship.
                - Politely ask about the application status.
                - Keep the message concise and natural.
                - Do not invent interviews, conversations, or promises.
                - Do not claim that the company has reviewed the application.
                - Do not sound demanding.

                Provide only the message text.
                Use placeholders where personal details are missing.
                """

                try:

                    with st.spinner(
                        "Gemini is preparing your follow-up message..."
                    ):

                        message = ask_gemini(prompt)

                    st.session_state["generated_followup"] = message

                except Exception as e:

                    st.error(
                        f"Unable to generate message: {e}"
                    )

            if "generated_followup" in st.session_state:

                st.subheader("Generated Follow-up Message")

                st.text_area(
                    "Review and edit your message",
                    value=st.session_state["generated_followup"],
                    height=250,
                    key="editable_followup"
                )

                st.caption(
                    "Review the message before sending it."
                )

        else:

            st.info(
                "No active applications available for follow-up messages."
            )

        st.divider()

        # Delete Application

        st.subheader("Delete Application")

        selected_delete_index = st.selectbox(
            "Select Application to Delete",
            range(len(applications)),
            format_func=lambda i: (
                f"{applications[i][0]} - "
                f"{applications[i][1]} "
                f"({applications[i][2]})"
            ),
            key="delete_application"
        )

        if st.button("Delete Selected Application"):

            selected_app = applications[selected_delete_index]

            delete_application(
                selected_app[0],
                selected_app[1],
                selected_app[2]
            )

            st.success("Application deleted successfully!")

            st.rerun()

        st.divider()

        # Edit Application Status

        st.subheader("Edit Application Status")

        edit_index = st.selectbox(
            "Choose Application to Edit",
            range(len(applications)),
            format_func=lambda i: (
                f"{applications[i][0]} - "
                f"{applications[i][1]} "
                f"({applications[i][2]})"
            ),
            key="edit_application"
        )

        new_status = st.selectbox(
            "New Status",
            [
                "Saved",
                "Applied",
                "Under Review",
                "Interview",
                "Selected",
                "Rejected"
            ],
            key="new_status"
        )

        if st.button("Update Application"):

            old_app = applications[edit_index]

            update_application(
                old_app[0],
                old_app[1],
                old_app[2],
                new_status
            )

            st.success("Application updated successfully!")

            st.rerun()

    else:

        st.info("No applications added yet.")
