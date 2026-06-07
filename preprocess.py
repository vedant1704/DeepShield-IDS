import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.model_selection import train_test_split
import joblib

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

CATEGORICAL_COLUMNS = ['protocol_type', 'service', 'flag']
NUMERIC_COLUMNS = [col for col in COLUMN_NAMES if col not in CATEGORICAL_COLUMNS + ['label']]
MODEL_DIR = Path('model')
DATASET_DIR = Path('dataset')


def load_dataset(file_path: Path) -> pd.DataFrame:
    if not file_path.exists():
        raise FileNotFoundError(f"Dataset file not found: {file_path}")
    return pd.read_csv(file_path, names=COLUMN_NAMES, header=None)


def create_binary_label(df: pd.DataFrame) -> pd.Series:
    return df['label'].apply(lambda x: 0 if x == 'normal' else 1)


def preprocess_features(
    X: pd.DataFrame,
    encoder: OneHotEncoder = None,
    scaler: StandardScaler = None,
    fit: bool = False
) -> np.ndarray:
    X_cat = X[CATEGORICAL_COLUMNS]
    X_num = X[NUMERIC_COLUMNS]

    if fit:
        encoder = OneHotEncoder(sparse_output=False, handle_unknown='ignore')
        X_cat_encoded = encoder.fit_transform(X_cat)
    else:
        X_cat_encoded = encoder.transform(X_cat)

    if fit:
        scaler = StandardScaler()
        X_num_scaled = scaler.fit_transform(X_num)
    else:
        X_num_scaled = scaler.transform(X_num)

    X_processed = np.hstack([X_num_scaled, X_cat_encoded])
    return X_processed, encoder, scaler


def prepare_training_data():
    train_path = DATASET_DIR / 'KDDTrain+.txt'
    test_path = DATASET_DIR / 'KDDTest+.txt'

    train_df = load_dataset(train_path)
    test_df = load_dataset(test_path)

    y_train = create_binary_label(train_df)
    y_test = create_binary_label(test_df)

    X_train = train_df.drop(columns=['label'])
    X_test = test_df.drop(columns=['label'])

    X_train_processed, encoder, scaler = preprocess_features(X_train, fit=True)
    X_test_processed, _, _ = preprocess_features(X_test, encoder=encoder, scaler=scaler, fit=False)

    return X_train_processed, X_test_processed, y_train.values, y_test.values, encoder, scaler


def save_artifacts(encoder: OneHotEncoder, scaler: StandardScaler):
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(encoder, MODEL_DIR / 'encoder.pkl')
    joblib.dump(scaler, MODEL_DIR / 'scaler.pkl')
    print(f"Saved encoder to {MODEL_DIR / 'encoder.pkl'}")
    print(f"Saved scaler to {MODEL_DIR / 'scaler.pkl'}")


def main():
    print("=" * 60)
    print("PHASE 2: DATA PREPROCESSING")
    print("=" * 60)
    print()
    
    try:
        print("Loading datasets...")
        X_train, X_test, y_train, y_test, encoder, scaler = prepare_training_data()
        
        print(f"✓ Training set shape: {X_train.shape}")
        print(f"  - Normal: {(y_train == 0).sum()}")
        print(f"  - Attack: {(y_train == 1).sum()}")
        print(f"  - Ratio: {(y_train == 0).sum() / len(y_train) * 100:.1f}% normal, {(y_train == 1).sum() / len(y_train) * 100:.1f}% attack")
        print()
        
        print(f"✓ Test set shape: {X_test.shape}")
        print(f"  - Normal: {(y_test == 0).sum()}")
        print(f"  - Attack: {(y_test == 1).sum()}")
        print(f"  - Ratio: {(y_test == 0).sum() / len(y_test) * 100:.1f}% normal, {(y_test == 1).sum() / len(y_test) * 100:.1f}% attack")
        print()
        
        print("Saving preprocessing artifacts...")
        save_artifacts(encoder, scaler)
        
        print()
        print("=" * 60)
        print("✓ PREPROCESSING COMPLETE")
        print("=" * 60)
        print()
        print("Artifacts saved:")
        print(f"  - {MODEL_DIR / 'encoder.pkl'} (categorical encoder)")
        print(f"  - {MODEL_DIR / 'scaler.pkl'} (feature scaler)")
        print()
        print("Ready for Phase 3: Model Training")
        
    except FileNotFoundError as e:
        print(f"✗ Error: {e}")
        print()
        print("Please generate or download the NSL-KDD dataset:")
        print("  - Run: python generate_sample_data.py (for synthetic test data)")
        print("  - Or: python download_dataset.py (for real NSL-KDD data)")
        return 1
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return 1
    
    return 0


if __name__ == '__main__':
    exit(main())
