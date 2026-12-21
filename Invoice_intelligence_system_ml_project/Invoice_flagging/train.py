from pathlib import Path
from data_preprocessing import load_vendor_invoice_data, split_data, scale_features, apply_label
from model_evaluation import train_random_forest, evaluate_classifier
import joblib

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODELS_DIR = PROJECT_ROOT / "models"

FEATURES = [
    "invoice_quantity",
    "invoice_dollars",
    "Freight",
    "total_item_quantity",
    "total_item_dollars"
]

TARGET = "flag_invoice"

def main():

    # Load data
    df = load_vendor_invoice_data()
    df = apply_label(df)

    # Prepare data
    X_train, X_test, y_train, y_test = split_data(df, FEATURES, TARGET)
    X_train_scaled, X_test_scaled = scale_features(
        X_train, X_test, MODELS_DIR / "scaler.pkl"
    )

    # Train and evaluate models
    grid_search = train_random_forest(X_train_scaled, y_train)

    evaluate_classifier(
        grid_search.best_estimator_,
        X_test_scaled,
        y_test,
        "Random Forest Classifier"
    )

    # Save best model
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(grid_search.best_estimator_, MODELS_DIR / "predict_flag_invoice.pkl")

if __name__ == "__main__":
    main()