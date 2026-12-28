
import streamlit as st
import requests

from modules.gemini_client import ask_gemini
from modules.database import create_database, add_application


API_URL = "https://mcp.youth4work.com/api/v1/public/tools/search_jobs"


def search_live_internships(keyword, city):

    payload = {
        "query": keyword,
        "city": city,
        "type": "internship",
        "page": 1
    }

    response = requests.post(
        API_URL,
        json=payload,
        timeout=30
    )

    response.raise_for_status()

    return response.json()


def display_internship(job, index):

    st.divider()

    company = (
        job.get("company")
        or job.get("companyName")
        or "Not specified"
    )

    role = (
        job.get("title")
        or job.get("jobTitle")
        or "Internship Role"
    )

    job_url = (
        job.get("url")
        or job.get("jobUrl")
        or job.get("applicationUrl")
        or ""
    )

    st.subheader(role)

    st.write("**Company:**", company)

    st.write(
        "**Location:**",
        job.get("city", "Not specified")
    )

    st.write(
        "**Type:**",
        job.get("type", "Internship")
    )

    salary = job.get("salaryLakhsPerYear")

    if salary:
        st.write("**Salary:**", salary, "LPA")

    skills = job.get("skills")

    if skills:
        st.write("**Required Skills:**", skills)

    # Apply button

    if isinstance(job_url, str) and job_url.startswith("https://"):

        st.link_button(
            "Apply on Youth4work",
            job_url
        )

    else:

        st.caption("Application URL is unavailable.")

    # Save button with duplicate prevention

    if st.button(
        "Save to My Applications",
        key=f"save_application_{index}"
    ):

        if company == "Not specified":

            st.warning(
                "Company name is unavailable. Cannot save this listing."
            )

        else:

            try:

                create_database()

                saved = add_application(
                    company,
                    role,
                    "Saved",
                    job_url if isinstance(job_url, str) else ""
                )

                if saved:

                    st.success(
                        f"{role} at {company} saved successfully!"
                    )

                else:

                    st.warning(
                        f"{role} at {company} is already saved!"
                    )

            except Exception as e:

                st.error(
                    f"Unable to save internship: {e}"
                )


def internship_research():

    create_database()

    # Preserve internship results across Streamlit reruns

    if "internship_results" not in st.session_state:
        st.session_state.internship_results = []

    st.title("Internship Research")

    st.write(
        "Discover internship opportunities "
        "based on your skills and interests."
    )

    st.divider()

    st.subheader("Your Internship Preferences")

    skills = [
        "Python",
        "Machine Learning",
        "Artificial Intelligence",
        "Java",
        "Data Science",
        "Web Development",
        "Generative AI",
        "AI Agents"
    ]

    selected_skill = st.selectbox(
        "Select your interested domain",
        skills
    )

    work_mode = st.selectbox(
        "Preferred work mode",
        ["Any", "Remote", "On-site", "Hybrid"]
    )

    city = st.text_input(
        "Preferred city",
        value="Chennai"
    )

    graduation_year = st.selectbox(
        "Expected graduation year",
        [2027, 2028, 2029, 2030]
    )

    experience_level = st.selectbox(
        "Your skill level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    additional_skills = st.text_input(
        "Other skills",
        placeholder="Python, FastAPI, SQL"
    )

    st.divider()

    st.subheader("Live Internship Listings")

    # Search internships

    if st.button("Search Live Internships"):

        if not city.strip():

            st.warning("Please enter a city.")

            st.session_state.internship_results = []

        else:

            try:

                with st.spinner("Searching live internships..."):

                    data = search_live_internships(
                        selected_skill,
                        city.strip()
                    )

                results = data.get("results", [])

                if not isinstance(results, list):
                    results = []

                # Filter internships by work mode

                if work_mode != "Any":

                    filtered_results = []

                    for job in results:

                        job_text = str(job).lower()

                        if work_mode.lower() in job_text:
                            filtered_results.append(job)

                    results = filtered_results

                # Store search results

                st.session_state.internship_results = results

            except requests.exceptions.RequestException as e:

                st.error(
                    f"Unable to fetch internships: {e}"
                )

                st.session_state.internship_results = []

            except (ValueError, AttributeError) as e:

                st.error(
                    f"Unexpected API response: {e}"
                )

                st.session_state.internship_results = []

    # Display saved search results

    results = st.session_state.internship_results

    if results:

        st.success(
            f"Found {len(results)} internship listings."
        )

        for index, job in enumerate(results):

            display_internship(job, index)

    else:

        st.info(
            "Search for internships to see available listings."
        )

    st.divider()

    # Gemini AI recommendations

    st.subheader("Gemini AI Internship Recommendations")

    if st.button("Generate AI Recommendations"):

        prompt = f"""
        Act as an AI internship and career advisor.

        Student details:

        Interested domain: {selected_skill}
        Preferred work mode: {work_mode}
        Preferred city: {city}
        Graduation year: {graduation_year}
        Skill level: {experience_level}
        Additional skills: {additional_skills}

        Provide:

        1. Five suitable internship roles.
        2. Required technical skills.
        3. Common eligibility requirements.
        4. A practical 30-day preparation roadmap.
        5. Three beginner-friendly project ideas.
        6. Resume and application tips.

        Do not invent real company vacancies, links,
        deadlines or stipends.

        Clearly label your response as AI-generated guidance.
        """

        try:

            with st.spinner(
                "Gemini AI is preparing recommendations..."
            ):

                recommendations = ask_gemini(prompt)

            st.success("Recommendations generated!")

            st.markdown(recommendations)

            st.download_button(
                "Download AI Recommendations",
                data=recommendations,
                file_name="Internship_Recommendations.txt",
                mime="text/plain"
            )

        except Exception as e:

            st.error(f"Gemini error: {e}")
