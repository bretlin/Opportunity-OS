import streamlit as st
from modules.gemini_client import ask_gemini
def career_coach():

    st.title("AI Career Coach")

    st.write(
        "Get a learning roadmap based on your career goal."
    )

    career_goal = st.selectbox(
        "Choose your career goal",
        [
            "Machine Learning Engineer",
            "AI Engineer",
            "Data Scientist",
            "Python Developer"
        ]
    )

    experience = st.selectbox(
        "Select your experience level",
        [
            "Beginner",
            "Intermediate",
            "Advanced"
        ]
    )

    roadmaps = {
        "Machine Learning Engineer": [
            "Python Programming",
            "NumPy and Pandas",
            "Statistics and Mathematics",
            "Machine Learning Algorithms",
            "Deep Learning",
            "Build ML Projects"
        ],

        "AI Engineer": [
            "Python Programming",
            "Machine Learning Basics",
            "Deep Learning",
            "Generative AI",
            "LLM APIs",
            "AI Agents and Projects"
        ],

        "Data Scientist": [
            "Python Programming",
            "SQL",
            "Statistics",
            "Data Analysis",
            "Machine Learning",
            "Data Visualization"
        ],

        "Python Developer": [
            "Python Fundamentals",
            "Object-Oriented Programming",
            "SQL and Databases",
            "FastAPI",
            "Git and GitHub",
            "Build Web Applications"
        ]
    }

    if st.button("Generate My Roadmap"):

        prompt = f"""
    Create a detailed learning roadmap for a student.

    Career Goal: {career_goal}
    Experience Level: {experience}

    Include:
    1. Skills to learn
    2. Learning sequence
    3. Free learning resources
    4. Practical projects
    5. A suggested 30-day plan

    Explain everything in beginner-friendly language.
    """

    try:
        with st.spinner("Gemini is creating your roadmap..."):

            roadmap = ask_gemini(prompt)

        st.subheader("Your AI-Generated Career Roadmap")
        st.write(roadmap)

    except Exception as e:
        st.error(f"Gemini error: {e}")