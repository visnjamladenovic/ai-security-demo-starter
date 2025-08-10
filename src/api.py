from fastapi import FastAPI
from pydantic import BaseModel, Field
import joblib
import pandas as pd
from pathlib import Path

app = FastAPI(title="AI Security Demo")

# Lazy-load models if available
DOS_MODEL_PATH = Path("models/dos_rf_v1.joblib")
MAL_MODEL_PATH = Path("models/mal_rf_v1.joblib")

_dos_model = None
_mal_model = None

def get_dos_model():
    global _dos_model
    if _dos_model is None and DOS_MODEL_PATH.exists():
        _dos_model = joblib.load(DOS_MODEL_PATH)
    return _dos_model

def get_mal_model():
    global _mal_model
    if _mal_model is None and MAL_MODEL_PATH.exists():
        _mal_model = joblib.load(MAL_MODEL_PATH)
    return _mal_model

class DoSFlow(BaseModel):
    # Minimal placeholder schema—adjust to your dataset's columns
    flow_duration: float = Field(..., description="duration of the flow in microseconds")
    tot_fwd_pkts: int
    tot_bwd_pkts: int
    totlen_fwd_pkts: float
    totlen_bwd_pkts: float

class FileFeatures(BaseModel):
    # Minimal placeholder schema for EMBER-like features
    size: int
    has_debug: int
    imports_count: int
    exports_count: int
    sections_count: int

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict/dos")
def predict_dos(flow: DoSFlow):
    model = get_dos_model()
    if model is None:
        return {"error": "DoS model not found. Train and save to models/ first."}
    X = pd.DataFrame([flow.dict()])
    y = int(model.predict(X)[0])
    p = float(model.predict_proba(X)[0,1])
    return {"prediction": y, "probability": p}

@app.post("/predict/malware")
def predict_malware(feats: FileFeatures):
    model = get_mal_model()
    if model is None:
        return {"error": "Malware model not found. Train and save to models/ first."}
    X = pd.DataFrame([feats.dict()])
    y = int(model.predict(X)[0])
    p = float(model.predict_proba(X)[0,1])
    return {"prediction": y, "probability": p}
