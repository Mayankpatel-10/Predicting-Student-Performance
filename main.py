import os
from preprocess import load_and_preprocess
from train_model import train_model
from src.evaluate import evaluate_model
from predict import predict_new

def main():
    data_path = 'data/studentperf.csv'

    print("\n🔹 Step 1: Loading and Preprocessing Data")
    X_train, X_test, y_train, y_test = load_and_preprocess(data_path)

    print("\n🔹 Step 2: Training Model")
    model = train_model(X_train, y_train)

    print("\n🔹 Step 3: Evaluating Model")
    evaluate_model(model, X_test, y_test)

    print("\n🔹 Step 4: Predicting for New Student")
    new_student = {
        "Gender": "Male",
        "AttendanceRate": 85,
        "StudyHoursPerWeek": 15,
        "AssignmentsCompleted": 8,
        "Participation": 7,
        "SleepHours": 6,
        "ParentalSupport": "Medium",
        "Online Classes Taken": True
    }
    predict_new(new_student)

if __name__ == "__main__":
    os.makedirs("models", exist_ok=True)
    main()
