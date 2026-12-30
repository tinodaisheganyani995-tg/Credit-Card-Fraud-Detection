
from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

# LOAD TRAINED MODEL
model_package = joblib.load("credit_card_fraud_model.pkl")

preprocessor = model_package["preprocessor"]
model = model_package["model"]
features = model_package["features"]

# TRANSACTION CATEGORIES
categories = [
    "entertainment",
    "food_dining",
    "gas_transport",
    "grocery_net",
    "grocery_pos",
    "health_fitness",
    "home",
    "kids_pets",
    "misc_net",
    "misc_pos",
    "personal_care",
    "shopping_net",
    "shopping_pos",
    "travel"
]


@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None
    risk_score = None
    error = None

    if request.method == "POST":

        try:
            # GET USER INPUT
            transaction = {
                "amt": float(request.form["amount"]),
                "category": request.form["category"],
                "gender": request.form["gender"],
                "transaction_hour": int(request.form["hour"]),
                "transaction_distance_km": float(
                    request.form["distance"]
                )
            }

            # CREATE DATAFRAME IN TRAINING FEATURE ORDER
            input_data = pd.DataFrame(
                [transaction],
                columns=features
            )

            # PREPROCESS INPUT
            processed_data = preprocessor.transform(input_data)

            # PREDICT
            result = model.predict(processed_data)[0]

            probabilities = model.predict_proba(processed_data)[0]

            risk_score = round(float(probabilities[1]) * 100, 2)

            if result == 1:
                prediction = "Fraudulent Transaction"
            else:
                prediction = "Legitimate Transaction"

        except (ValueError, KeyError, TypeError):
            error = "Please enter valid transaction details."

    return render_template(
        "index.html",
        prediction=prediction,
        risk_score=risk_score,
        error=error,
        categories=categories
    )


if __name__ == "__main__":
    app.run(debug=True)
