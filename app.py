import streamlit as st
from model.predict import inference

st.set_page_config(page_title="Salary Predictor", page_icon="💼", layout="centered")

st.title("💼 Employee Salary Prediction")
st.write("Enter employee details below to estimate annual compensation based on experience, education, and role.")

COMMON_JOBS = [
    "Software Engineer",
    "Data Analyst",
    "Senior Data Scientist",
    "Project Manager",
    "Marketing Manager",
    "Sales Associate",
    "HR Manager",
    "Product Manager",
    "Financial Analyst",
    "Director of Operations",
    "Other (Type custom title)"
]

with st.form("salary_form"):
    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age", min_value=18, max_value=70, value=28, step=1)
        gender = st.selectbox("Gender", ["Male", "Female"])
        education = st.selectbox("Education Level", ["Bachelor's", "Master's", "PhD"])

    with col2:
        experience = st.number_input("Years of Experience", min_value=0.0, max_value=45.0, value=4.0, step=0.5)
        selected_job = st.selectbox("Job Title", COMMON_JOBS)
        custom_job = st.text_input("If 'Other', enter Job Title:", placeholder="e.g., DevOps Engineer")

    submitted = st.form_submit_button("Predict Salary", use_container_width=True)

if submitted:
    if experience > (age - 16):
        st.warning("Years of experience seems high relative to age. Please double-check your inputs.")
    else:
        job_title = custom_job.strip() if (selected_job == "Other (Type custom title)" and custom_job.strip()) else selected_job

        payload = {
            "age": age,
            "gender": gender,
            "education": education,
            "job_title": job_title,
            "experience": experience
        }

        result = inference(payload)

        st.divider()
        st.subheader("Estimated Annual Salary")
        st.metric(label="Predicted Compensation", value=f"${result['predicted_salary']:,.2f}")

        st.info(
            f"**Expected Market Range:** ${result['range_low']:,.2f} – ${result['range_high']:,.2f}\n\n"
            f"*Explanation:* Estimate generated from a tuned Random Forest model using **{experience} years** "
            f"of experience, **{education}** education, and role **{job_title}**."
        )
