# Employee Attrition Predictor

A machine learning-based web application that predicts the likelihood of employee attrition based on various workplace, compensation, professional experience, and employee satisfaction factors.

The project uses Python, Scikit-learn, and Flask to provide an interactive interface where users can enter employee details and receive an attrition prediction along with its estimated probability.

## Live Demo

**Try the application here:**

https://employee-attrition-prediction-xz5k.onrender.com

## Features

- **Employee Attrition Prediction:** Predicts whether an employee is likely to leave the organization.
- **Probability Estimation:** Displays the estimated probability of employee attrition.
- **Multi-step Form:** Collects employee information through an organized, step-by-step interface.
- **Multiple Input Factors:** Considers job details, compensation, work conditions, professional experience, and satisfaction levels.
- **Machine Learning Model:** Uses Logistic Regression for prediction.
- **Web Deployment:** Deployed using Render.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and preprocessing |
| Scikit-learn | Model training and prediction |
| Flask | Backend web framework |
| HTML & CSS | Frontend development |
| JavaScript | Form navigation and interactivity |
| Joblib | Model serialization |
| Gunicorn | Production WSGI server |
| Render | Application deployment |

## Machine Learning

The project uses the IBM HR Analytics Employee Attrition dataset.

The dataset is used to train and evaluate multiple classification algorithms:

- Logistic Regression
- Random Forest Classifier
- Decision Tree Classifier

After evaluating the models, Logistic Regression was selected based on its performance, particularly its recall.

### Model Performance

| Model | Accuracy | Precision | Recall | F1-Score |
|---|---:|---:|---:|---:|
| Logistic Regression | 74.15% | 35.05% | 72.34% | 47.22% |
| Random Forest | 84.01% | 50.00% | 42.55% | 45.98% |
| Decision Tree | 79.59% | 35.56% | 34.04% | 34.78% |

The dataset has an imbalanced target distribution, so accuracy alone is not sufficient to evaluate model performance.

Logistic Regression was chosen because it achieved the highest recall among the evaluated models.

### Input Features

The model uses 17 employee-related features:

- Department
- Job Role
- Job Level
- Business Travel
- Monthly Income
- Overtime
- Distance From Home
- Total Working Years
- Years At Company
- Years In Current Role
- Years Since Last Promotion
- Years With Current Manager
- Number Of Companies Worked
- Job Satisfaction
- Environment Satisfaction
- Work-Life Balance
- Job Involvement

## Project Structure

```text
FAI-LAB_sem5/
│
├── app/
│   ├── static/
│   │   └── style.css
│   │
│   ├── templates/
│   │   └── index.html
│   │
│   └── app.py
│
├── dataset/
│   ├── customer_support_tickets.csv
│   └── hr_attrition_clean.csv
│
├── models/
│   ├── attrition_model.pkl
│   └── model_info.pkl
│
├── notebooks/
│   └── employee_attrition.ipynb
│
├── requirements.txt
└── README.md
```

## Running Locally

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd FAI-LAB_sem5
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python app/app.py
```

Open the following URL in your browser:

```text
http://127.0.0.1:5000
```

## Deployment

The application is deployed on **Render** using Gunicorn as the WSGI server.

**Build Command:**

```bash
pip install -r requirements.txt
```

**Start Command:**

```bash
gunicorn app.app:app
```

## Disclaimer

This project was developed for educational purposes to demonstrate the application of machine learning in predicting employee attrition.

Predictions are based on patterns in the training dataset and should not be treated as definitive assessments of individual employees or used as the sole basis for employment-related decisions.
