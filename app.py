from pathlib import Path

import pandas as pd
import streamlit as st

from src.tracker import category_counts, generate_briefing, load_events


DATA_PATH = Path(__file__).parent / "data" / "regulatory_events.csv"


st.set_page_config(page_title="HK Virtual Asset Regulatory Tracker", layout="wide")
st.title("HK Virtual Asset Regulatory Tracker")
st.caption("Portfolio demo: public-source monitoring for virtual asset regulation in Hong Kong.")

events = load_events(DATA_PATH)
df = pd.read_csv(DATA_PATH)

col1, col2, col3 = st.columns(3)
col1.metric("Tracked events", len(events))
col2.metric("Regulators / sources", df["regulator"].nunique())
col3.metric("Risk themes", df["risk_theme"].nunique())

st.subheader("Risk themes")
st.bar_chart(pd.DataFrame(category_counts(events).items(), columns=["risk_theme", "count"]).set_index("risk_theme"))

st.subheader("Event register")
st.dataframe(df, use_container_width=True)

st.subheader("Generated briefing")
st.markdown(generate_briefing(events))
