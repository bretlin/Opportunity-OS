
import streamlit as st
import sys
import re
from pathlib import Path

# Project path
sys.path.append(str(Path(__file__).resolve().parent.parent))

# Import modules
from modules.gemini_client import ask_gemini
from modules.internship_research import internship_research
from modules.eligibility_checker import eligibility_checker
from modules.skill_matcher import skill_matcher
from modules.career_coach import career_coach
from modules.application_manager import application_manager
from modules.dashboard import dashboard
from modules.interview_prep import interview_prep

# Page configuration
st.set_page_config(
    page_title="Opportunity OS",
    page_icon="🚀",
    layout="wide"
)

# Main heading
st.title("Opportunity OS")
st.subheader("Your Career. Intelligently Connected.")

st.write(
    "An AI-powered career assistant designed "
    "to help students discover opportunities."
)

# Sidebar
st.sidebar.title("Navigation")

menu = st.sidebar.selectbox(
    "Choose a module",
    [
        "Dashboard",
        "Resume Analyzer",
        "Internship Research",
        "Eligibility Checker",
        "Skill Matcher",
        "Career Coach",
        "Application Manager",
        "Interview Preparation"
    ]
)

# Main content
st.header(menu)

# Dashboard
if menu == "Dashboard":

    dashboard()

# Resume Analyzer
elif menu == "Resume Analyzer":

    st.write("Upload your resume to begin analysis.")

    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf"]
    )

    if uploaded_file:

        st.success("Resume uploaded successfully!")

        from pypdf import PdfReader

        reader = PdfReader(uploaded_file)

        resume_text = "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        )

        if resume_text.strip():

            # Display extracted resume
            st.subheader("Extracted Resume Content")

            st.text_area(
                "Resume Text",
                resume_text,
                height=300
            )

            # Detect technical skills
            skills_list = [
                "Python",
                "Java",
                "C++",
                "Machine Learning",
                "Deep Learning",
                "Artificial Intelligence",
                "SQL",
                "HTML",
                "CSS",
                "JavaScript",
                "FastAPI",
                "Streamlit",
                "TensorFlow",
                "PyTorch",
                "Pandas",
                "NumPy",
                "Scikit-learn"
            ]

            found_skills = []

            for skill in skills_list:

                if skill.lower() in resume_text.lower():

                    found_skills.append(skill)

            st.subheader("Skills Detected")

            if found_skills:

                st.write(found_skills)

            else:

                st.warning("No matching skills found.")

            # Generate basic resume report
            report = "OPPORTUNITY OS - RESUME REPORT\n\n"

            report += f"Total Skills Found: {len(found_skills)}\n\n"

            report += "DETECTED SKILLS:\n"

            for skill in found_skills:

                report += f"- {skill}\n"

            st.download_button(
                label="Download Resume Report",
                data=report,
                file_name="resume_analysis.txt",
                mime="text/plain"
            )

            # Gemini AI Resume Review
            st.divider()

            st.subheader("AI Resume Review")

            if st.button("Analyze Resume with Gemini"):

                prompt = f"""
                Act as a professional resume reviewer.

                Analyze this resume:

                {resume_text}

                Provide the following:

                1. Overall Resume Score: XX/100.
                2. Technical Skills Identified.
                3. Resume Strengths.
                4. Resume Weaknesses.
                5. Missing Technical Skills for an AIML student.
                6. Suggestions to improve the resume.
                7. Final recommendation for an AI/ML internship.

                Give honest, beginner-friendly feedback.
                Explain why you assigned the score.
                """

                try:

                    with st.spinner(
                        "Gemini is reviewing your resume..."
                    ):

                        feedback = ask_gemini(prompt)

                    st.subheader("Gemini AI Feedback")

                    # Extract resume score
                    score_match = re.search(
                        r"(?i)(?:score(?:\s*out\s*of\s*100)?\s*[:\-]?\s*)(\d{1,3})|(\d{1,3})\s*/\s*100",
                        feedback
                    )

                    if score_match:

                        score = int(
                            score_match.group(1) or score_match.group(2)
                        )

                        if 0 <= score <= 100:

                            st.metric(
                                "Your Resume Score",
                                f"{score}/100"
                            )

                            st.progress(score)

                        else:

                            st.info(
                                "Resume score could not be identified."
                            )

                    else:

                        st.info(
                            "Resume score could not be identified."
                        )

                    # Display AI feedback
                    st.write(feedback)

                    # Download AI feedback
                    st.download_button(
                        label="Download AI Resume Report",
                        data=feedback,
                        file_name="AI_Resume_Report.txt",
                        mime="text/plain"
                    )

                except Exception as e:

                    st.error(f"Gemini error: {e}")

        else:

            st.warning("No readable text found in this PDF.")

# Internship Research
elif menu == "Internship Research":

    internship_research()

# Eligibility Checker
elif menu == "Eligibility Checker":

    eligibility_checker()

# Skill Matcher
elif menu == "Skill Matcher":

    skill_matcher()

# Career Coach
elif menu == "Career Coach":

    career_coach()

# Application Manager
elif menu == "Application Manager":

    application_manager()

# Interview Preparation
elif menu == "Interview Preparation":

    interview_prep()
