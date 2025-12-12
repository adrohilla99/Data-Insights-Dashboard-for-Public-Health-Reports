import streamlit as st
import requests
import pandas as pd
import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.visualizer import Visualizer

API_URL = "http://127.0.0.1:5000/api"

def fetch_api_data(endpoint: str) -> list | dict:
    """Fetch data from API."""
    try:
        response = requests.get(f"{API_URL}{endpoint}")
        if response.status_code == 200:
            return response.json()
        return []
    except Exception:
        return []

def main():
    st.set_page_config(page_title="Global Disease Dashboard", layout="wide")
    st.title("Global Disease Outbreak Dashboard (Measles)")

    # Sidebar
    st.sidebar.header("Controls")
    if st.sidebar.button("Refresh Data"):
        with st.spinner("Updating data..."):
            try:
                requests.post(f"{API_URL}/update")
                st.success("Data updated!")
            except:
                st.error("Failed to update data.")

    # Fetch Data
    data = fetch_api_data("/data")
    stats = fetch_api_data("/stats")
    
    if not data:
        st.error("Could not load data. Ensure the server is running.")
        return

    df = pd.DataFrame(data)
    viz = Visualizer()

    # KPI Row
    if stats:
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Total Records", stats.get('total_records', 0))
        c2.metric("Mean Rate", f"{stats.get('mean_rate', 0):.2f}")
        c3.metric("Max Rate", stats.get('max_rate', 0))
        c4.metric("Countries", stats.get('countries_count', 0))

    # Visualizations
    st.subheader("Global Spread")
    map_fig = viz.plot_choropleth(df)
    if map_fig: st.plotly_chart(map_fig, use_container_width=True)

    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Trends Over Time")
        trend_fig = viz.plot_trend(df)
        if trend_fig: st.plotly_chart(trend_fig, use_container_width=True)
    
    with c2:
        st.subheader("Top Affected Countries")
        top_fig = viz.plot_top_countries(df)
        if top_fig: st.plotly_chart(top_fig, use_container_width=True)

if __name__ == "__main__":
    main()
