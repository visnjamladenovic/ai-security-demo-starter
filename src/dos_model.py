import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix
from sklearn.ensemble import RandomForestClassifier

def train_dos(csv_path: str, label_col: str = "label", model_out: str = "models/dos_rf_v1.joblib"):
    df = pd.read_csv(csv_path)
    X = df.drop(columns=[label_col])
    y = df[label_col].astype(int)

    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)

    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(Xtr, ytr)

    pred = model.predict(Xte)
    proba = model.predict_proba(Xte)[:,1]

    print(classification_report(yte, pred))
    print("ROC-AUC:", roc_auc_score(yte, proba))
    print("Confusion matrix:\n", confusion_matrix(yte, pred))

    joblib.dump(model, model_out)
    print(f"Saved model to {model_out}")

if __name__ == "__main__":
    # Example: python src/dos_model.py data/sample/dos_sample.csv
    import sys
    train_dos(sys.argv[1] if len(sys.argv) > 1 else "data/sample/dos_sample.csv")
