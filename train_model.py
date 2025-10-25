import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import mean_absolute_error, r2_score
import joblib
import os

print("🚀 Training Student Performance Prediction Model...")

# Load dataset
df = pd.read_csv('data/studentperf.csv')

print("✅ Dataset loaded!")
print(f"📊 Shape: {df.shape}")
print(f"📋 Columns: {df.columns.tolist()}")
print("\n🔍 First 3 rows:")
print(df.head(3))

# Data Cleaning
print("\n🧹 Cleaning data...")
df_clean = df.copy()

# Handle missing values in target
if 'FinalGrade' in df_clean.columns:
    df_clean = df_clean.dropna(subset=['FinalGrade'])

# Fill missing numerical values
numerical_cols = ['AttendanceRate', 'StudyHoursPerWeek', 'PreviousGrade', 'ExtracurricularActivities']
for col in numerical_cols:
    if col in df_clean.columns:
        df_clean[col] = df_clean[col].fillna(df_clean[col].median())

# Fill missing categorical values
categorical_cols = ['Gender', 'ParentalSupport']
for col in categorical_cols:
    if col in df_clean.columns:
        df_clean[col] = df_clean[col].fillna(df_clean[col].mode()[0] if not df_clean[col].mode().empty else 'Unknown')

print(f"📊 Cleaned data shape: {df_clean.shape}")

# Select features and target - Use only available columns
available_features = []
for col in ['AttendanceRate', 'StudyHoursPerWeek', 'PreviousGrade', 'ExtracurricularActivities', 'Gender', 'ParentalSupport']:
    if col in df_clean.columns:
        available_features.append(col)

print(f"🎯 Available features: {available_features}")

X = df_clean[available_features]
y = df_clean['FinalGrade']

print(f"📊 Features: {X.shape[1]}, Target: {y.shape[0]}")
print(f"🎯 Target stats - Min: {y.min():.2f}, Max: {y.max():.2f}, Mean: {y.mean():.2f}")

# Preprocessing
print("\n🔧 Preprocessing data...")
X_processed = X.copy()

# Encode categorical variables
label_encoders = {}
categorical_features = []

for col in ['Gender', 'ParentalSupport']:
    if col in X_processed.columns:
        le = LabelEncoder()
        X_processed[col] = le.fit_transform(X_processed[col].astype(str))
        label_encoders[col] = le
        categorical_features.append(col)

# Scale numerical features
scaler = StandardScaler()
numerical_features = []
for col in ['AttendanceRate', 'StudyHoursPerWeek', 'PreviousGrade', 'ExtracurricularActivities']:
    if col in X_processed.columns:
        numerical_features.append(col)

if numerical_features:
    X_processed[numerical_features] = scaler.fit_transform(X_processed[numerical_features])

print(f"📈 Processed features shape: {X_processed.shape}")
print(f"🔤 Categorical features: {categorical_features}")
print(f"🔢 Numerical features: {numerical_features}")

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X_processed, y, test_size=0.2, random_state=42
)

print(f"📊 Training set: {X_train.shape}")
print(f"📊 Testing set: {X_test.shape}")

# Train model
print("\n🤖 Training Random Forest model...")
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42,
    max_depth=10,
    min_samples_split=5,
    min_samples_leaf=2
)

model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"✅ Model trained successfully!")
print(f"📈 Mean Absolute Error: {mae:.2f}")
print(f"📈 R² Score: {r2:.4f}")

# Save model
os.makedirs('models', exist_ok=True)
model_data = {
    'model': model,
    'scaler': scaler,
    'label_encoders': label_encoders,
    'feature_columns': available_features,
    'feature_names': X_processed.columns.tolist(),
    'categorical_features': categorical_features,
    'numerical_features': numerical_features
}

joblib.dump(model_data, 'models/student_model.pkl')
print("💾 Model saved as 'models/student_model.pkl'")

# Test predictions
print("\n🧪 Testing predictions:")
test_cases = [
    # High performer
    {'AttendanceRate': 95, 'StudyHoursPerWeek': 25, 'PreviousGrade': 90, 
     'ExtracurricularActivities': 2, 'Gender': 'Female', 'ParentalSupport': 'High'},
    # Average
    {'AttendanceRate': 80, 'StudyHoursPerWeek': 15, 'PreviousGrade': 75, 
     'ExtracurricularActivities': 1, 'Gender': 'Male', 'ParentalSupport': 'Medium'},
    # Low performer
    {'AttendanceRate': 65, 'StudyHoursPerWeek': 8, 'PreviousGrade': 60, 
     'ExtracurricularActivities': 0, 'Gender': 'Male', 'ParentalSupport': 'Low'}
]

for i, test_data in enumerate(test_cases, 1):
    # Create test DataFrame with only available features
    test_input = {k: v for k, v in test_data.items() if k in available_features}
    test_df = pd.DataFrame([test_input])
    
    # Preprocess
    test_processed = test_df.copy()
    
    # Label encode categorical variables
    for col in categorical_features:
        le = label_encoders[col]
        # Handle unseen labels
        if test_input[col] in le.classes_:
            test_processed[col] = le.transform([test_input[col]])[0]
        else:
            test_processed[col] = le.transform([le.classes_[0]])[0]
    
    # Scale numerical features
    if numerical_features:
        test_processed[numerical_features] = scaler.transform(test_processed[numerical_features])
    
    # Ensure correct column order
    test_processed = test_processed[X_processed.columns]
    
    prediction = model.predict(test_processed)
    print(f"Test {i}: {prediction[0]:.2f}")

print("\n🎉 Training completed! Run 'python app.py' to start the web app.")