import os
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for, flash
import pandas as pd
import numpy as np
import joblib
from preprocess import CATEGORICAL_COLUMNS, NUMERIC_COLUMNS, preprocess_features

app = Flask(__name__)
app.secret_key = 'replace-this-with-a-secure-secret'
BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / 'model'
DATASET_DIR = BASE_DIR / 'dataset'

MODEL_PATH = MODEL_DIR / 'ids_model.pkl'
ENCODER_PATH = MODEL_DIR / 'encoder.pkl'
SCALER_PATH = MODEL_DIR / 'scaler.pkl'

model = None
encoder = None
scaler = None
analytics_stats = {}


def load_artifacts():
    global model, encoder, scaler
    try:
        if not MODEL_PATH.exists():
            raise FileNotFoundError(f'Model file not found at {MODEL_PATH}. Run train_model.py first.')
        if not ENCODER_PATH.exists():
            raise FileNotFoundError(f'Encoder file not found at {ENCODER_PATH}. Run preprocess.py first.')
        if not SCALER_PATH.exists():
            raise FileNotFoundError(f'Scaler file not found at {SCALER_PATH}. Run preprocess.py first.')

        model = joblib.load(MODEL_PATH)
        encoder = joblib.load(ENCODER_PATH)
        scaler = joblib.load(SCALER_PATH)
        print('✓ Loaded model artifacts successfully')
    except FileNotFoundError as e:
        print(f'✗ Error: {e}')
        raise


def compute_analytics():
    try:
        if not (DATASET_DIR / 'KDDTest+.txt').exists():
            return {
                'total': 0,
                'attack_count': 0,
                'normal_count': 0,
                'accuracy': 0.0,
                'normal_pct': 0,
                'attack_pct': 0
            }

        COLUMN_NAMES = [
            'duration', 'protocol_type', 'service', 'flag', 'src_bytes', 'dst_bytes',
            'land', 'wrong_fragment', 'urgent', 'hot', 'num_failed_logins',
            'logged_in', 'num_compromised', 'root_shell', 'su_attempted', 'num_root',
            'num_file_creations', 'num_shells', 'num_access_files', 'num_outbound_cmds',
            'is_host_login', 'is_guest_login', 'count', 'srv_count', 'serror_rate',
            'srv_serror_rate', 'rerror_rate', 'srv_rerror_rate', 'same_srv_rate',
            'diff_srv_rate', 'srv_diff_host_rate', 'dst_host_count', 'dst_host_srv_count',
            'dst_host_same_srv_rate', 'dst_host_diff_srv_rate', 'dst_host_same_src_port_rate',
            'dst_host_srv_diff_host_rate', 'dst_host_serror_rate', 'dst_host_srv_serror_rate',
            'dst_host_rerror_rate', 'dst_host_srv_rerror_rate', 'label'
        ]
        
        df_test = pd.read_csv(DATASET_DIR / 'KDDTest+.txt', names=COLUMN_NAMES, header=None)
        y_true = df_test['label'].apply(lambda x: 0 if x == 'normal' else 1).values
        X_test = df_test.drop(columns=['label'])
        X_test_processed, _, _ = preprocess_features(X_test, encoder=encoder, scaler=scaler, fit=False)
        y_pred = model.predict(X_test_processed)

        total = len(y_pred)
        attack_count = int((y_pred == 1).sum())
        normal_count = int((y_pred == 0).sum())
        accuracy = float((y_pred == y_true).sum() / total) if total else 0.0

        return {
            'total': total,
            'attack_count': attack_count,
            'normal_count': normal_count,
            'accuracy': round(accuracy * 100, 2),
            'normal_pct': round(normal_count / total * 100, 1) if total else 0,
            'attack_pct': round(attack_count / total * 100, 1) if total else 0
        }
    except Exception as e:
        print(f'✗ Error computing analytics: {e}')
        return {
            'total': 0,
            'attack_count': 0,
            'normal_count': 0,
            'accuracy': 0.0,
            'normal_pct': 0,
            'attack_pct': 0
        }



def preprocess_single_row(data: dict):
    payload = {**{col: data.get(col, '') for col in CATEGORICAL_COLUMNS + NUMERIC_COLUMNS}}
    row = pd.DataFrame([payload])
    for numeric in NUMERIC_COLUMNS:
        row[numeric] = pd.to_numeric(row[numeric], errors='coerce').fillna(0)
    X_processed, _, _ = preprocess_features(row, encoder=encoder, scaler=scaler, fit=False)
    return X_processed


@app.route('/')
def home():
    return render_template('index.html', analytics=analytics_stats)


@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if request.method == 'POST':
        try:
            features = {key: request.form[key] for key in CATEGORICAL_COLUMNS + NUMERIC_COLUMNS}
            X_processed = preprocess_single_row(features)
            probability = model.predict_proba(X_processed)[0][1]
            prediction = model.predict(X_processed)[0]
            result = 'Attack' if prediction == 1 else 'Normal'
            confidence = round(max(probability, 1 - probability) * 100, 2)
            return render_template('result.html', result=result, confidence=confidence, source='single')
        except Exception as exc:
            flash(f'Error processing prediction: {exc}', 'danger')
            return redirect(url_for('predict'))

    return render_template('predict.html')


@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        file = request.files.get('file')
        if not file or file.filename == '':
            flash('Please upload a CSV file.', 'warning')
            return redirect(request.url)

        try:
            df = pd.read_csv(file)
        except Exception:
            flash('Unable to read the uploaded file. Make sure it is a valid CSV.', 'danger')
            return redirect(request.url)

        missing_columns = [col for col in CATEGORICAL_COLUMNS + NUMERIC_COLUMNS if col not in df.columns]
        if missing_columns:
            flash(f'Missing required columns: {", ".join(missing_columns)}', 'danger')
            return redirect(request.url)

        df = df[CATEGORICAL_COLUMNS + NUMERIC_COLUMNS].copy()
        for numeric in NUMERIC_COLUMNS:
            df[numeric] = pd.to_numeric(df[numeric], errors='coerce').fillna(0)

        X_processed, _, _ = preprocess_features(df, encoder=encoder, scaler=scaler, fit=False)
        predictions = model.predict(X_processed)
        results = [
            {'record': idx + 1, 'prediction': 'Attack' if pred == 1 else 'Normal'}
            for idx, pred in enumerate(predictions)
        ]
        return render_template('result.html', source='batch', results=results)

    return render_template('upload.html')


@app.route('/analytics')
def analytics():
    return render_template('analytics.html', analytics=analytics_stats)


if __name__ == '__main__':
    print("=" * 60)
    print("PHASE 4: FLASK APPLICATION")
    print("=" * 60)
    print()
    
    try:
        print("Initializing application...")
        load_artifacts()
        print()
        
        print("Computing analytics...")
        analytics_data = compute_analytics()
        analytics_stats.update(analytics_data)
        print(f"✓ Analytics computed ({analytics_stats['total']} test records analyzed)")
        print()
        
        print("=" * 60)
        print("✓ APPLICATION READY")
        print("=" * 60)
        print()
        print("Starting Flask development server...")
        print("Open your browser to: http://127.0.0.1:5000")
        print()
        print("Press CTRL+C to stop the server")
        print()
        
        app.run(debug=True)
    
    except FileNotFoundError as e:
        print(f"✗ Initialization Error: {e}")
        print()
        print("Setup Instructions:")
        print("  1. Generate or download dataset:")
        print("     - python generate_sample_data.py (for testing)")
        print("     - python download_dataset.py (for real data)")
        print("  2. Preprocess the data:")
        print("     - python preprocess.py")
        print("  3. Train the model:")
        print("     - python train_model.py")
        print("  4. Run the Flask app:")
        print("     - python app.py")
        exit(1)
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        exit(1)
