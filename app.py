from flask import Flask, render_template, request, jsonify
import pandas as pd
import joblib
import os

# Correct flask app initialization
app = Flask(__name__)

# Load model
try:
    model_data = joblib.load('models/student_model.pkl')
    model = model_data['model']
    scaler = model_data['scaler']
    label_encoders = model_data['label_encoders']
    feature_columns = model_data['feature_columns']
    categorical_features = model_data['categorical_features']
    numerical_features = model_data['numerical_features']
    print("✅ Model and preprocessing objects loaded successfully!")
    print(f"📋 Available features: {feature_columns}")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    model = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['GET', 'POST'])
def predict_page():
    if request.method == 'POST':
        return handle_prediction()
    return render_template('predict.html')

def handle_prediction():
    if model is None:
        return render_template('predict.html', error='Model not loaded properly. Please train the model first.')
    
    try:
        # Get form data with defaults
        data = {}
        
        # Numerical features
        if 'AttendanceRate' in feature_columns:
            data['AttendanceRate'] = float(request.form.get('AttendanceRate', 85))
        if 'StudyHoursPerWeek' in feature_columns:
            data['StudyHoursPerWeek'] = float(request.form.get('StudyHoursPerWeek', 15))
        if 'PreviousGrade' in feature_columns:
            data['PreviousGrade'] = float(request.form.get('PreviousGrade', 75))
        if 'ExtracurricularActivities' in feature_columns:
            data['ExtracurricularActivities'] = int(request.form.get('ExtracurricularActivities', 1))
        
        # Categorical features
        if 'Gender' in feature_columns:
            data['Gender'] = request.form.get('Gender', 'Male')
        if 'ParentalSupport' in feature_columns:
            data['ParentalSupport'] = request.form.get('ParentalSupport', 'Medium')
        
        print(f"📥 Received data: {data}")
        
        # Create DataFrame
        input_df = pd.DataFrame([data])
        
        # Preprocess data
        processed_df = input_df.copy()
        
        # Label encode categorical variables
        for col in categorical_features:
            le = label_encoders[col]
            # Handle unseen labels
            if data[col] not in le.classes_:
                processed_df[col] = le.classes_[0]  # Use first class as default
            else:
                processed_df[col] = data[col]
            processed_df[col] = le.transform(processed_df[col])
        
        # Scale numerical features
        if numerical_features:
            processed_df[numerical_features] = scaler.transform(processed_df[numerical_features])
        
        # Ensure correct column order
        processed_df = processed_df[model_data['feature_names']]
        
        # Make prediction
        prediction = model.predict(processed_df)[0]
        
        print(f"🎯 Prediction: {prediction:.2f}")
        
        return render_template('results.html', 
                             prediction=round(prediction, 2),
                             input_data=data)
        
    except Exception as e:
        print(f"❌ Prediction error: {e}")
        return render_template('predict.html', error=str(e))

@app.route('/api/test')
def test_model():
    if model is None:
        return "Model not loaded"
    
    # Test with sample data
    test_data = {
        'AttendanceRate': 85,
        'StudyHoursPerWeek': 20, 
        'PreviousGrade': 80,
        'ExtracurricularActivities': 2,
        'Gender': 'Female',
        'ParentalSupport': 'High'
    }
    
    # Filter to only available features
    test_data = {k: v for k, v in test_data.items() if k in feature_columns}
    
    test_df = pd.DataFrame([test_data])
    processed_df = test_df.copy()
    
    # Preprocess
    for col in categorical_features:
        le = label_encoders[col]
        processed_df[col] = le.transform(processed_df[col])
    
    if numerical_features:
        processed_df[numerical_features] = scaler.transform(processed_df[numerical_features])
    
    processed_df = processed_df[model_data['feature_names']]
    
    prediction = model.predict(processed_df)[0]
    return f"Test prediction: {prediction:.2f}"

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)