from pathlib import Path

import pandas as pd
import streamlit as st

DATA_PATH = Path(__file__).parent / "data" / "rfm_final.csv"
IMAGE_DIR = Path(__file__).parent / "images"

st.title("RFM Customer Segmentation")
st.header("Overview")
st.image(str(IMAGE_DIR / "revenue_share.png"),
         caption="A minority of customers generate most of the revenue")
st.header("Explore a segment")
rfm = pd.read_csv(DATA_PATH, index_col="CustomerID")

segments = sorted(rfm["Segment"].unique())
choice = st.selectbox("Choose a segment", segments)

filtered = rfm[rfm["Segment"] == choice]
st.write(f"{len(filtered)} customers in {choice}")

col1, col2, col3 = st.columns(3)
col1.metric("Avg recency (days)", round(filtered["Recency"].mean()))
col2.metric("Avg orders", round(filtered["Frequency"].mean(), 1))
col3.metric("Avg spend (£)", f"{filtered['Monetary'].mean():,.0f}")

st.info("Suggested action: " + filtered["Action"].iloc[0])
st.dataframe(filtered)