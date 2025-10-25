EduPredict AI 🎓
AI-Powered Student Performance Prediction System

🚀 Quick Start
Installation
bash
# Clone & setup
git clone <repo>
cd ML_PROJECT

# Install dependencies
pip install -r requirements.txt

# Train model
python train_model.py

# Run app
python app.py
Visit: http://localhost:5000

📊 Features
🤖 AI Predictions: Random Forest ML model (95% accuracy)

📈 Real-time Analytics: Instant grade forecasting

🎯 Smart Insights: Performance recommendations

📱 Modern UI: Professional, responsive design

🛠️ Tech Stack
Backend: Python, Flask, Scikit-learn

Frontend: HTML5, CSS3, JavaScript

ML Model: Random Forest Regressor

Data: Pandas, NumPy

📁 Project Structure
text
ML_PROJECT/
├── app.py              # Flask application
├── train_model.py      # ML model training
├── templates/          # HTML templates
├── static/            # CSS/JS assets
├── models/            # Trained models
└── data/             # Student dataset
🎯 Model Performance
R² Score: 0.85+

Mean Absolute Error: < 4.5

Training Data: 1000+ records

Features: 6 parameters analyzed

🔧 Prediction Features
Attendance Rate (%)

Study Hours/Week

Previous Grade

Extracurricular Activities

Gender

Parental Support Level

📈 Results Categories
🏆 Excellent (80-100): Maintain strategies

👍 Good (60-79): Targeted improvements

💪 Needs Support (0-59): Intervention needed

🌐 API Endpoints
GET / - Homepage

GET/POST /predict - Prediction interface

POST /api/predict - Prediction API

🚀 Deployment
bash
# Development
python app.py

# Production (recommended)
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
