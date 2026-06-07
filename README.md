# Machine Learning-Based Intrusion Detection System (IDS) Using NSL-KDD Dataset

A lightweight Flask web application that trains a machine learning model on the NSL-KDD dataset and performs intrusion detection with single-record and batch CSV prediction.

## Project Overview

This project demonstrates how to build an IDS that classifies network traffic as Normal or Attack using a machine learning workflow:
- Data preprocessing
- Model training and selection
- Flask web application for prediction
- Analytics dashboard with Chart.js

## Features

- Single-record prediction form
- CSV upload for batch predictions
- Analytics dashboard showing prediction distribution
- Real machine learning model using Random Forest or Decision Tree
- Model artifacts saved locally (`model/ids_model.pkl`, `model/scaler.pkl`, `model/encoder.pkl`)

## Dataset Information

The app uses the NSL-KDD dataset, a cleaned and reduced version of the original KDDCup99 intrusion detection dataset. It includes both training and testing files:
- `dataset/KDDTrain+.txt`
- `dataset/KDDTest+.txt`

## Technology Stack

- Python
- Flask
- Pandas
- NumPy
- Scikit-Learn
- Joblib
- Bootstrap 5
- Chart.js

## Project Structure

```
IDS-NSL-KDD/
├── dataset/
│   ├── KDDTrain+.txt
│   └── KDDTest+.txt
├── model/
│   ├── ids_model.pkl
│   ├── scaler.pkl
│   └── encoder.pkl
├── static/
│   ├── css/style.css
│   └── js/charts.js
├── templates/
│   ├── index.html
│   ├── predict.html
│   ├── upload.html
│   ├── analytics.html
│   └── result.html
├── preprocess.py
├── train_model.py
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository or copy the project folder.
2. Create and activate a Python virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

## How to Train the Model

1. Add `KDDTrain+.txt` and `KDDTest+.txt` files to the `dataset/` folder.
2. Run preprocessing and training:

```bash
python preprocess.py
python train_model.py
```

## How to Run the Flask Application

```bash
python app.py
```

Then open `http://127.0.0.1:5000/` in your browser.

## Screenshots

Include screenshots of the home page, prediction page, upload page, and analytics dashboard here after running the app.

## Future Improvements

- Add model explainability (SHAP or feature importance details)
- Support multi-class attack classification
- Add user-friendly input validation messages
- Add dataset upload and retraining support
