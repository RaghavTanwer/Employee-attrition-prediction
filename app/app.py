from flask import Flask, render_template, request
import joblib
import pandas as pd
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR, "..", "models", "attrition_model.pkl"
)

INFO_PATH = os.path.join(
    BASE_DIR, "..", "models", "model_info.pkl"
)

model = joblib.load(MODEL_PATH)
model_info = joblib.load(INFO_PATH)
print("Expected features:", len(model.feature_names_in_))
print("Feature names:", list(model.feature_names_in_))

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:
        employee_data = {
            "Department": request.form["Department"],
            "JobRole": request.form["JobRole"],
            "JobLevel": int(request.form["JobLevel"]),
            "BusinessTravel": request.form["BusinessTravel"],
            "MonthlyIncome": int(request.form["MonthlyIncome"]),
            "OverTime": request.form["OverTime"],
            "DistanceFromHome": int(request.form["DistanceFromHome"]),
            "TotalWorkingYears": int(request.form["TotalWorkingYears"]),
            "YearsAtCompany": int(request.form["YearsAtCompany"]),
            "YearsInCurrentRole": int(request.form["YearsInCurrentRole"]),
            "YearsSinceLastPromotion": int(request.form["YearsSinceLastPromotion"]),
            "YearsWithCurrManager": int(request.form["YearsWithCurrManager"]),
            "NumCompaniesWorked": int(request.form["NumCompaniesWorked"]),
            "JobSatisfaction": int(request.form["JobSatisfaction"]),
            "EnvironmentSatisfaction": int(request.form["EnvironmentSatisfaction"]),
            "WorkLifeBalance": int(request.form["WorkLifeBalance"]),
            "JobInvolvement": int(request.form["JobInvolvement"])
        }

        input_df = pd.DataFrame([employee_data])

        prediction = model.predict(input_df)[0]

        probability = model.predict_proba(input_df)[0]

        classes = list(model.classes_)

        attrition_probability = probability[
            classes.index("Yes")
        ] 

        return render_template(
            "index.html",
            prediction=prediction,
            probability=round(attrition_probability, 2)
        )

    except (ValueError, KeyError) as error:
        return render_template(
            "index.html",
            error=f"Invalid or missing input: {error}"
        ), 400


if __name__ == "__main__":
    app.run(debug=False)