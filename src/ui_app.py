import streamlit as st
import pandas as pd
import requests

st.set_page_config(page_title="AI Security Demo", layout="wide")

st.title("Multi-purpose AI Security Demo")
st.caption("Module A: DoS detection (flow-level). Module B: Malware detection (static features).")

api_base = st.text_input("API base URL", value="http://127.0.0.1:8000")

tab1, tab2, tab3 = st.tabs(["DoS Detector", "Malware Detector", "About"])

with tab1:
    st.subheader("Single flow prediction")
    with st.form("dos_form"):
        flow_duration = st.number_input("flow_duration (μs)", value=1000.0)
        tot_fwd_pkts = st.number_input("tot_fwd_pkts", value=10, step=1)
        tot_bwd_pkts = st.number_input("tot_bwd_pkts", value=5, step=1)
        totlen_fwd_pkts = st.number_input("totlen_fwd_pkts", value=500.0)
        totlen_bwd_pkts = st.number_input("totlen_bwd_pkts", value=300.0)
        submitted = st.form_submit_button("Predict DoS")
    if submitted:
        payload = {
            "flow_duration": flow_duration,
            "tot_fwd_pkts": int(tot_fwd_pkts),
            "tot_bwd_pkts": int(tot_bwd_pkts),
            "totlen_fwd_pkts": float(totlen_fwd_pkts),
            "totlen_bwd_pkts": float(totlen_bwd_pkts),
        }
        try:
            r = requests.post(f"{api_base}/predict/dos", json=payload, timeout=10)
            st.json(r.json())
        except Exception as e:
            st.error(str(e))

    st.divider()
    st.subheader("Batch CSV prediction")
    file = st.file_uploader("Upload CSV with the same columns", type=["csv"], key="dos_csv")
    if file is not None:
        df = pd.read_csv(file)
        st.dataframe(df.head())
        if st.button("Send to API"):
            try:
                # For a simple demo, call row-by-row
                results = []
                for _, row in df.iterrows():
                    r = requests.post(f"{api_base}/predict/dos", json=row.to_dict(), timeout=10)
                    results.append(r.json())
                st.write(results[:5])
            except Exception as e:
                st.error(str(e))

with tab2:
    st.subheader("Single file features")
    with st.form("mal_form"):
        size = st.number_input("size (bytes)", value=2000000, step=1)
        has_debug = st.selectbox("has_debug", [0, 1], index=0)
        imports_count = st.number_input("imports_count", value=50, step=1)
        exports_count = st.number_input("exports_count", value=2, step=1)
        sections_count = st.number_input("sections_count", value=6, step=1)
        submitted2 = st.form_submit_button("Predict Malware")
    if submitted2:
        payload = {
            "size": int(size),
            "has_debug": int(has_debug),
            "imports_count": int(imports_count),
            "exports_count": int(exports_count),
            "sections_count": int(sections_count),
        }
        try:
            r = requests.post(f"{api_base}/predict/malware", json=payload, timeout=10)
            st.json(r.json())
        except Exception as e:
            st.error(str(e))

with tab3:
    st.markdown("""
    ### About
    - This UI talks to a local FastAPI server for predictions.
    - Train your models and save them into `models/` as `.joblib` files.
    - Use `data/sample/` to keep tiny demo CSVs for live presentations.
    """)
