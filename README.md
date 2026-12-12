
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
