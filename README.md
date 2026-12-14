
🌿 **FloraAI – AI-Powered Plant Disease & Disorder Detector**

FloraAI is an AI-powered plant disease detection application that uses Deep Learning and Computer Vision to identify plant diseases from uploaded leaf images.

The application analyzes leaf images using a trained MobileNetV2 model and predicts the most likely disease category. It provides disease information, prediction confidence, and recommendations to help users understand potential plant health problems.

### ✨ Key Features 

- 🌱 **AI-Based Disease Detection:** Predict plant disease categories from leaf images.
- 🧠 **Deep Learning Model:** Uses MobileNetV2 with TensorFlow/Keras.
- 📸 **Image Upload:** Upload plant leaf images for analysis.
- 📊 **Prediction Dashboard:** View predicted disease and confidence score.
- 🔍 **Grad-CAM Visualization:** Helps visualize image regions influencing the model's prediction.
- 💡 **Disease Recommendations:** Provides useful plant care and disease management suggestions.
- ⚡ **Web Application:** Interactive Streamlit dashboard.
- 🔗 **REST API:** FastAPI backend for prediction-related endpoints.
- 🐳 **Docker Support:** Containerized application for deployment.

### 🎯 Project Objective

The goal of FloraAI is to demonstrate how Artificial Intelligence, Deep Learning, and Computer Vision can support early plant disease identification and make plant health information more accessible.

### ⚠️ Disclaimer

FloraAI provides AI-generated predictions for educational and informational purposes. Predictions are not a substitute for professional agricultural diagnosis.

### 👩‍💻 Developed With

Built as an AI/ML portfolio project to explore practical applications of Deep Learning and Computer Vision.
# FloraAI - Plant Disease & Disorder Detector

An AI-powered plant health monitoring system using
Deep Learning and Computer Vision.

## Technologies

- Python
- TensorFlow / Keras
- MobileNetV2
- Streamlit
- FastAPI
- SQLite
- OpenCV
- Plotly
- Docker

## Features

- Plant disease classification
- Healthy leaf recognition
- Visible disorder classification
- AI prediction confidence
- Disease information
- Prevention recommendations
- Historical scan log
- Analytics dashboard
- REST API

## Installation

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Train Model

```powershell
python train.py
```

## Run Dashboard

```powershell
streamlit run app/streamlit_app.py
```

## Run API

```powershell
uvicorn api.main:app --reload
```

## API Documentation

http://127.0.0.1:8000/docs

## Dashboard

http://localhost:8501

## Deployed Website
 https://plant-disease-disorder-detector-1.onrender.com
