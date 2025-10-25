import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np

def evaluate_model(model, X_test, y_test):
    y_pred = model.predict(X_test)

    # ✅ Model Evaluation
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    print("Mean Squared Error:", mse)
    print("R² Score:", r2)

    # ---------- 📊 Actual vs Predicted Scatter Plot ----------
    plt.figure(figsize=(8, 6))
    sns.scatterplot(x=y_test, y=y_pred, alpha=0.7, color='teal')
    plt.title("Actual vs Predicted Performance")
    plt.xlabel("Actual Grades")
    plt.ylabel("Predicted Grades")
    plt.tight_layout()
    plt.show()
    # --------------------------------------------------------

    # ---------- 📉 Residual Distribution Plot ----------
    residuals = y_test - y_pred
    plt.figure(figsize=(8, 5))
    sns.histplot(residuals, kde=True, color='orange')
    plt.title("Residual Distribution (Error Analysis)")
    plt.xlabel("Prediction Error")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.show()
    # --------------------------------------------------------

    return mse, r2
