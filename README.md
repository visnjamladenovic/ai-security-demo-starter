# Multi-purpose AI Security Demo (DoS + Malware)

This is a **teaching/demo** project that shows:
- **Module A:** DoS / intrusion detection from *flow-level* features.
- **Module B:** Malware detection from *static file features* (e.g., EMBER).

## Quick start
```bash
# 1) Create venv
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2) Install deps
pip install -r requirements.txt

# 3) Run API (FastAPI + uvicorn)
uvicorn src.api:app --reload

# 4) Run UI (Streamlit)
streamlit run src.ui_app.py
```

## Project layout
```
/data            # raw, processed, and sample data
/models          # saved models (.joblib)
/notebooks       # EDA/training experiments
/src             # source code
/tests           # unit tests
```

## Datasets (recommended)
- **Network DoS:** CIC-IDS-2018 *or* UNSW-NB15 (use provided flow features).
- **Malware static:** EMBER (PE file static features), safe CSV/feather. 

> For your first pass, use **small balanced subsets** (e.g., 5k benign vs 5k DoS; 5k benign vs 5k malware). Copy them into `data/sample/` for the UI demo.

## Safety
This project **does not execute unknown files**. Malware module uses **static features only**.
