import joblib
import pandas as pd

# Load model and scaler
rf_model = joblib.load("models/failure_prediction_model.pkl")
scaler = joblib.load("models/scaler.pkl")


def predict_failure(machine_data):
    """
    machine_data should be a dictionary:
    {
        "Type": 1,
        "Air temperature [K]": 300,
        "Process temperature [K]": 310,
        "Rotational speed [rpm]": 1500,
        "Torque [Nm]": 40,
        "Tool wear [min]": 100
    }
    """

    df = pd.DataFrame([machine_data])

    scaled = scaler.transform(df)

    prediction = rf_model.predict(scaled)[0]

    probability = rf_model.predict_proba(scaled)[0][1]

    return prediction, probability