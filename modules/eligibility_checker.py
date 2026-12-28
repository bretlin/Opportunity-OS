import streamlit as st

def eligibility_checker():

    st.title("Eligibility Checker")

    st.write(
        "Check whether you meet the sample internship requirements."
    )

    cgpa = st.number_input(
        "Enter your CGPA",
        min_value=0.0,
        max_value=10.0,
        value=7.0,
        step=0.1
    )

    graduation_year = st.selectbox(
        "Expected graduation year",
        [2027, 2028, 2029, 2030]
    )

    degree = st.selectbox(
        "Select your degree",
        ["BE", "BTech", "BSc", "MCA", "Other"]
    )

    if st.button("Check Eligibility"):

        reasons = []

        if cgpa < 7.0:
            reasons.append("Minimum CGPA required is 7.0.")

        if graduation_year != 2028:
            reasons.append("This sample opportunity is for 2028 graduates.")

        if degree not in ["BE", "BTech"]:
            reasons.append("This sample opportunity requires BE or BTech.")

        if reasons:
            st.error("Not eligible for this sample opportunity.")

            for reason in reasons:
                st.write("- " + reason)

        else:
            st.success("Eligible for this sample opportunity!")

        st.caption("Demo rules only. Actual internship requirements may differ.")
