# Employee Salary Prediction

A machine learning project that predicts employee annual salary based on age, gender, education level, job title, and years of experience, with a Streamlit web app.

## Dataset

[Salary Data](https://raw.githubusercontent.com/Pranjali1049/Salary_Prediction/main/Salary_Data.csv) loaded directly in the notebook.

## Workflow

- Data cleaning and exploratory analysis
- Imputation, one-hot encoding, and standard scaling
- Models: Linear Regression, Random Forest, and a tuned Random Forest (`GridSearchCV`)
- Evaluation: MAE, RMSE, and R²

## Project Structure

| File | Description |
| :--- | :--- |
| `Salary_Prediction.ipynb` | Analysis, model training, and evaluation |
| `app.py` | Streamlit web app |
| `model/preprocess.py` | Input formatting and education level normalization |
| `model/predict.py` | Model loading and salary prediction with range estimation |
| `model/salary_model.pkl` | Saved model |
| `requirements.txt` | Dependencies |

## How to Run

```bash
git clone https://github.com/DoomEternal195/Salary-Prediction.git
cd Salary-Prediction
pip install -r requirements.txt
streamlit run app.py
```
