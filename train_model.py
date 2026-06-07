import joblib
from pathlib import Path
import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report, confusion_matrix
from preprocess import prepare_training_data, save_artifacts

MODEL_DIR = Path('model')


def evaluate_model(model, X_test, y_test):
    predictions = model.predict(X_test)
    return {
        'accuracy': accuracy_score(y_test, predictions),
        'precision': precision_score(y_test, predictions, zero_division=0),
        'recall': recall_score(y_test, predictions, zero_division=0),
        'f1': f1_score(y_test, predictions, zero_division=0),
        'report': classification_report(y_test, predictions, target_names=['Normal', 'Attack']),
        'confusion': confusion_matrix(y_test, predictions)
    }


def print_evaluation(name, metrics):
    print(f"\n{name} Evaluation")
    print(f"Accuracy : {metrics['accuracy']:.4f}")
    print(f"Precision: {metrics['precision']:.4f}")
    print(f"Recall   : {metrics['recall']:.4f}")
    print(f"F1 Score : {metrics['f1']:.4f}\n")
    print(metrics['report'])
    print('Confusion Matrix:')
    print(metrics['confusion'])


def choose_best_model(results):
    best_name, best_data = max(results.items(), key=lambda item: item[1]['f1'])
    print(f"Best model selected: {best_name} (F1 Score = {best_data['f1']:.4f})")
    return best_name


def main():
    print("=" * 60)
    print("PHASE 3: MACHINE LEARNING MODEL TRAINING")
    print("=" * 60)
    print()
    
    try:
        print("Loading preprocessed data...")
        X_train, X_test, y_train, y_test, encoder, scaler = prepare_training_data()
        save_artifacts(encoder, scaler)
        
        print(f"✓ Training set: {X_train.shape[0]} samples, {X_train.shape[1]} features")
        print(f"✓ Test set: {X_test.shape[0]} samples, {X_test.shape[1]} features")
        print()
        
        # Initialize models
        models = {
            'Decision Tree': DecisionTreeClassifier(max_depth=15, random_state=42),
            'Random Forest': RandomForestClassifier(n_estimators=100, max_depth=15, random_state=42, n_jobs=-1)
        }
        
        # Train and evaluate models
        results = {}
        print("Training models...")
        print("-" * 60)
        for name, model in models.items():
            print(f"\nTraining {name}...")
            model.fit(X_train, y_train)
            metrics = evaluate_model(model, X_test, y_test)
            results[name] = metrics
            print_evaluation(name, metrics)
        
        # Select best model
        print()
        print("=" * 60)
        print("MODEL SELECTION")
        print("=" * 60)
        
        best_model_name = choose_best_model(results)
        best_model_obj = models[best_model_name]
        best_metrics = results[best_model_name]
        
        print()
        print(f"✓ Selected: {best_model_name}")
        print(f"  Accuracy:  {best_metrics['accuracy']:.4f}")
        print(f"  Precision: {best_metrics['precision']:.4f}")
        print(f"  Recall:    {best_metrics['recall']:.4f}")
        print(f"  F1 Score:  {best_metrics['f1']:.4f}")
        
        # Save model
        MODEL_DIR.mkdir(parents=True, exist_ok=True)
        joblib.dump(best_model_obj, MODEL_DIR / 'ids_model.pkl')
        print()
        print("=" * 60)
        print("✓ MODEL TRAINING COMPLETE")
        print("=" * 60)
        print()
        print("Artifacts saved:")
        print(f"  - {MODEL_DIR / 'ids_model.pkl'} (trained model)")
        print(f"  - {MODEL_DIR / 'encoder.pkl'} (categorical encoder)")
        print(f"  - {MODEL_DIR / 'scaler.pkl'} (feature scaler)")
        print()
        print("Ready for Phase 4: Flask Application")
        
        return 0
        
    except FileNotFoundError as e:
        print(f"✗ Error: {e}")
        print()
        print("Please run preprocessing first:")
        print("  - python preprocess.py")
        return 1
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return 1


if __name__ == '__main__':
    exit(main())
