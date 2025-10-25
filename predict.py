import joblib
import pandas as pd

def predict_new(new_student):
    # Load model and feature names
    model, feature_names = joblib.load("models/student_model.pkl")

    # Convert new data into DataFrame
    data = pd.DataFrame([new_student])

    # Ensure missing columns are handled
    for col in feature_names:
        if col not in data.columns:
            data[col] = 0  # add missing columns with default value

    # Select features in correct order
    data = data[feature_names]

    # Convert categorical features to numeric if needed
    data = pd.get_dummies(data, drop_first=True)

    # Align columns with model training columns (fill missing ones)
    model_features = feature_names
    for col in model_features:
        if col not in data.columns:
            data[col] = 0
    data = data[model_features]

    # Make prediction
    prediction = model.predict(data)[0]
    print("\n🎯 Predicted Final Grade for New Student:", round(prediction, 2))
