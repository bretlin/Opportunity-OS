
import streamlit as st

from modules.gemini_client import ask_gemini


def interview_prep():

    st.title("AI Interview Preparation Assistant")

    st.write(
        "Prepare for technical and HR interviews with Gemini AI."
    )

    st.divider()

    # Select Job Role

    st.subheader("Choose Your Interview Role")

    role = st.selectbox(
        "Select Job Role",
        [
            "Machine Learning Engineer",
            "AI Engineer",
            "Data Scientist",
            "Python Developer",
            "Generative AI Engineer"
        ]
    )

    # Select Experience Level

    experience = st.selectbox(
        "Experience Level",
        [
            "Beginner",
            "Intermediate",
            "Advanced"
        ]
    )

    # Select Interview Type

    interview_type = st.selectbox(
        "Interview Type",
        [
            "Technical Interview",
            "HR Interview",
            "Mixed Interview"
        ]
    )

    # Number of Questions

    question_count = st.slider(
        "Number of Questions",
        min_value=5,
        max_value=15,
        value=5
    )

    st.divider()

    # Generate Questions

    if st.button("Generate Interview Questions"):

        prompt = f"""
        Act as an experienced technical interviewer.

        Create {question_count} interview questions for:

        Job Role: {role}
        Experience Level: {experience}
        Interview Type: {interview_type}

        Requirements:
        1. Questions must match the selected experience level.
        2. Include practical and concept-based questions.
        3. Number each question clearly.
        4. Avoid repeating questions.
        5. Keep questions relevant to real internship interviews.
        """

        try:

            with st.spinner("Generating interview questions..."):

                questions = ask_gemini(prompt)

            st.session_state["interview_questions"] = questions

        except Exception as e:

            st.error(f"Unable to generate questions: {e}")

    # Display Questions

    if "interview_questions" in st.session_state:

        st.subheader("Your Interview Questions")

        st.write(
            st.session_state["interview_questions"]
        )

    st.divider()

    # Answer Practice

    st.subheader("Practice Your Answer")

    question = st.text_area(
        "Enter an interview question"
    )

    answer = st.text_area(
        "Write your answer",
        height=180
    )

    if st.button("Evaluate My Answer"):

        if question.strip() and answer.strip():

            prompt = f"""
            Act as a technical interview evaluator.

            Job Role: {role}
            Experience Level: {experience}

            Interview Question:
            {question}

            Candidate Answer:
            {answer}

            Evaluate the answer.

            Provide:
            1. Score out of 10.
            2. What was correct.
            3. What was missing.
            4. How to improve the answer.
            5. An example of a better answer.

            Be constructive and beginner-friendly.
            Do not claim this is an official interview assessment.
            """

            try:

                with st.spinner("Evaluating your answer..."):

                    feedback = ask_gemini(prompt)

                st.subheader("AI Interview Feedback")

                st.write(feedback)

            except Exception as e:

                st.error(f"Evaluation failed: {e}")

        else:

            st.warning(
                "Please enter both the question and your answer."
            )

