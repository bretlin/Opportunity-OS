import streamlit as st

def skill_matcher():

    st.title("Skill Matcher")

    st.write(
        "Find the skills you need to learn for your dream job."
    )

    current_skills = st.multiselect(
        "Select your current skills",
        [
            "Python",
            "Java",
            "Machine Learning",
            "Deep Learning",
            "SQL",
            "HTML",
            "CSS",
            "JavaScript",
            "FastAPI",
            "Streamlit",
            "Pandas",
            "NumPy"
        ]
    )

    target_role = st.selectbox(
        "Choose your target job role",
        [
            "Machine Learning Engineer",
            "AI Engineer",
            "Data Scientist",
            "Python Developer"
        ]
    )

    required_skills = {
        "Machine Learning Engineer": [
            "Python", "Machine Learning", "Deep Learning",
            "SQL", "Pandas", "NumPy"
        ],
        "AI Engineer": [
            "Python", "Machine Learning", "Deep Learning",
            "FastAPI", "SQL"
        ],
        "Data Scientist": [
            "Python", "Machine Learning", "SQL",
            "Pandas", "NumPy"
        ],
        "Python Developer": [
            "Python", "SQL", "FastAPI", "JavaScript"
        ]
    }

    if st.button("Match My Skills"):

        required = required_skills[target_role]

        matched = [
            skill for skill in required
            if skill in current_skills
        ]

        missing = [
            skill for skill in required
            if skill not in current_skills
        ]

        st.subheader("Your Skill Match Results")

        st.metric(
            "Skills Matched",
            f"{len(matched)}/{len(required)}"
        )

        st.write("**Skills You Already Have:**")

        if matched:
            st.success(", ".join(matched))
        else:
            st.info("No matching skills yet.")

        st.write("**Skills You Need to Learn:**")

        if missing:
            st.warning(", ".join(missing))
        else:
            st.success("You have all the listed skills!")

        st.caption(
            "These are sample role requirements, not an employer assessment."
        )
