import pandas as pd

def prepare_input(age: int, gender: str, education: str, job_title: str, experience: float) -> pd.DataFrame:
    education_map = {
        "Bachelor's Degree": "Bachelor's",
        "Master's Degree": "Master's",
        "phD": "PhD"
    }
    clean_edu = education_map.get(education, education)

    input_df = pd.DataFrame([{
        "Age": int(age),
        "Gender": str(gender).strip(),
        "Education Level": str(clean_edu).strip(),
        "Job Title": str(job_title).strip(),
        "Years of Experience": float(experience)
    }])

    return input_df
