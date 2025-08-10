"""
Utilities to load, clean, and split datasets for the demo.
Fill in functions to match the columns of your chosen datasets.
"""
from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

def load_network_sample(path: str) -> pd.DataFrame:
    return pd.read_csv(path)

def train_val_test_split(df: pd.DataFrame, label_col: str, test_size=0.2, val_size=0.1, random_state=42):
    X = df.drop(columns=[label_col])
    y = df[label_col].astype(int)
    X_train, X_temp, y_train, y_temp = train_test_split(X, y, test_size=(test_size+val_size), stratify=y, random_state=random_state)
    rel_val = val_size / (test_size + val_size)
    X_val, X_test, y_val, y_test = train_test_split(X_temp, y_temp, test_size=(1 - rel_val), stratify=y_temp, random_state=random_state)
    return (X_train, y_train), (X_val, y_val), (X_test, y_test)
