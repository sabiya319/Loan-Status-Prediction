from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# Load model
model = joblib.load("loan_predictor_forest.pkl")

@app.route("/", methods=["GET", "POST"])
def home():
    prediction_text = ""

    if request.method == "POST":
        x1 = float(request.form["loan_id"])
        x2 = float(request.form["dependents"])
        x3 = float(request.form["income"])
        x4 = float(request.form["loan_amount"])
        x5 = float(request.form["loan_term"])
        x6 = float(request.form["cibil"])
        x7 = float(request.form["residential"])
        x8 = float(request.form["commercial"])
        x9 = float(request.form["luxury"])
        x10 = float(request.form["bank"])
        x11 = float(request.form["self_employed"])
        x12 = float(request.form["educated"])

        user_input = np.array([[x1,x2,x3,x4,x5,x6,x7,x8,x9,x10,x11,x12]])
        result = model.predict(user_input)

        prediction = int(round(result[0]))

        if prediction == 0:
            prediction_text = "Loan Approved ✅"
        else:
            prediction_text = "Loan Rejected ❌"

    return render_template("index.html", prediction=prediction_text)

if __name__ == "__main__":
    app.run(debug=True)
