# Credit Card Fraud Detection – FraudGuard AI

An end-to-end Machine Learning project that detects potentially fraudulent credit card transactions using classification algorithms. The project includes data analysis, feature engineering, model evaluation and a Flask web application.

## Project Overview

Credit card fraud is a major challenge in digital financial transactions. Identifying fraudulent transactions accurately is important for reducing financial losses and protecting customers.

**FraudGuard AI** uses machine learning to classify transactions as legitimate or potentially fraudulent based on transaction characteristics.

## Objectives

- Analyse credit card transaction data.
- Identify patterns associated with fraudulent transactions.
- Handle imbalanced transaction classes.
- Train and compare multiple machine learning models.
- Evaluate model performance using appropriate classification metrics.
- Deploy the selected model through a web application.

## Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Flask
- HTML and CSS
- Joblib
- Render

## Project Workflow

1. **Data Collection:** Loaded the training and testing transaction datasets.
2. **Data Cleaning:** Checked missing values and duplicate records.
3. **Exploratory Data Analysis:** Investigated fraud distribution, transaction amounts, categories, gender and transaction times.
4. **Feature Engineering:** Created transaction hour and transaction distance features.
5. **Feature Selection:** Selected five relevant input features.
6. **Data Preprocessing:** Applied StandardScaler to numerical features and OneHotEncoder to categorical features.
7. **Class Imbalance Handling:** Used class weighting to address the imbalance between legitimate and fraudulent transactions.
8. **Model Training:** Trained and compared three classification algorithms.
9. **Model Evaluation:** Evaluated models using accuracy, precision, recall, F1-score and ROC-AUC.
10. **Deployment:** Saved the selected model and integrated it into a Flask web application.

## Features Used

| Feature | Description |
|---|---|
| amt | Transaction amount |
| category | Transaction category |
| gender | Cardholder gender |
| transaction_hour | Hour when the transaction occurred |
| transaction_distance_km | Distance between cardholder and merchant locations |

**Target variable:** `is_fraud`

- `0` – Legitimate transaction
- `1` – Fraudulent transaction

## Machine Learning Models

Three classification algorithms were evaluated:

- Logistic Regression
- Decision Tree
- Random Forest

### Model Performance

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 87.84% | 2.32% | 74.13% | 4.50% | 90.78% |
| Decision Tree | 99.74% | 65.26% | 70.07% | 67.58% | 84.96% |
| Random Forest | 99.76% | 66.28% | 77.72% | 71.55% | 97.14% |

### Selected Model: Random Forest

Random Forest was selected because it achieved the highest F1-score and ROC-AUC among the evaluated models.

It provided a stronger balance between identifying fraudulent transactions and limiting false fraud predictions.

## Feature Importance

The Random Forest model identified the following important features:

1. Transaction amount
2. Transaction hour
3. Transaction distance
4. Transaction category
5. Gender

Transaction amount and transaction hour were the most influential features in the trained model.

## Web Application – FraudGuard AI

The trained model was integrated into a Flask web application.

Users can enter transaction details and receive:

- A predicted transaction classification.
- A model-estimated fraud score.
- A result indicating whether the transaction is classified as legitimate or fraudulent.

## Project Structure

```text
Credit-Card-Fraud-Detection/
│
├── app.py
├── credit_card_fraud_model.pkl
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

## Running the Project Locally

Clone the repository:

```bash
git clone https://github.com/tinodaisheganyani995-tg/Credit-Card-Fraud-Detection.git
```

Navigate to the project directory:

```bash
cd Credit-Card-Fraud-Detection
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Flask application:

```bash
python app.py
```

Open your browser:

```text
https://credit-card-fraud-detection-2-nn3g.onrender.com/
```

## Deployment

The Flask application is deployed using Render.

**Live Application:** [Insert your Render URL here]

## Key Learning Outcomes

- Exploratory data analysis on imbalanced datasets.
- Feature engineering and selection.
- Categorical encoding and numerical scaling.
- Training and comparing classification models.
- Evaluating models beyond accuracy.
- Saving and loading trained machine learning models.
- Integrating machine learning models into Flask applications.
- Deploying a Python web application online.

## Limitations

- The model is a demonstration and should not be used as a production banking fraud detection system.
- The displayed fraud score is a model estimate and is not necessarily a calibrated probability.
- Real-world deployment would require further validation, monitoring and security controls.

## Author

**Tinodaishe Ganyani**

B.Tech – Artificial Intelligence and Data Science

Machine Learning Internship Project – CodSoft

---

*Built as part of the CodSoft Machine Learning Internship.*