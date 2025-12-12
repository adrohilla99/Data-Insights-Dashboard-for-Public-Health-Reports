import streamlit as st
import requests
import pandas as pd
import sys
import os
import time

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.visualizer import Visualizer
from src.analyzer import Analyzer
from src.logger import setup_logger

API_URL = "http://127.0.0.1:5000/api"
logger = setup_logger("Frontend")

def fetch_api_data(endpoint: str, params: dict = None) -> list | dict:
    """Fetch data from API."""
    try:
        response = requests.get(f"{API_URL}{endpoint}", params=params)
        if response.status_code == 200:
            return response.json()
        return []
    except Exception as e:
        logger.error(f"API Fetch Error: {e}")
        return []

def fetch_metadata() -> dict:
    """Fetch metadata from API."""
    try:
        response = requests.get(f"{API_URL}/metadata")
        if response.status_code == 200:
            return response.json()
        return {}
    except Exception as e:
        logger.error(f"Metadata Fetch Error: {e}")
        return {}

def main():
    st.set_page_config(page_title="Global Disease Dashboard", layout="wide")
    
    # --- Sidebar Filters ---
    st.sidebar.title("Disease Outbreak Dashboard")
    st.sidebar.markdown("Analysis of **Measles Reported Cases** (WHO Data)")
    st.sidebar.markdown("---")
    
    metadata = fetch_metadata()
    
    if metadata:
        st.sidebar.header("Filter Options")
        min_year = metadata.get('min_year', 2000)
        max_year = metadata.get('max_year', 2023)
        
        if min_year < max_year:
            selected_years = st.sidebar.slider(
                "Select Year Range",
                min_value=min_year,
                max_value=max_year,
                value=(min_year, max_year)
            )
        else:
            selected_years = (min_year, max_year)
            
        countries = metadata.get('countries', [])
        selected_countries = st.sidebar.multiselect("Select Countries", options=countries)
        
        params = {
            'start_year': selected_years[0],
            'end_year': selected_years[1],
            'countries': selected_countries
        }
        data = fetch_api_data("/data", params=params)
    else:
        st.sidebar.warning("Backend API offline.")
        data = []

    df = pd.DataFrame(data)
    viz = Visualizer()
    analyzer = Analyzer()

    # --- Tabs ---
    tab1, tab2, tab3 = st.tabs(["Dashboard", "Data Management", "About"])

    # --- Tab 1: Dashboard ---
    with tab1:
        st.title("Global Disease Outbreak Analysis")
        if df.empty:
            st.info("No data available. Please fetch data in 'Data Management'.")
        else:
            # Metrics
            stats = analyzer.get_summary_stats(df)
            c1, c2, c3, c4, c5 = st.columns(5)
            c1.metric("Total Records", stats.get('total_records', 0))
            c2.metric("Mean Rate", f"{stats.get('mean_rate', 0):.2f}")
            c3.metric("Max Rate", stats.get('max_rate', 0))
            c4.metric("Min Rate", stats.get('min_rate', 0))
            c5.metric("Countries", stats.get('countries_count', 0))
            
            st.markdown("---")
            
            # Visualizations
            c1, c2 = st.columns([1.5, 1])
            with c1:
                st.subheader("Geographic Spread")
                map_fig = viz.plot_choropleth(df)
                if map_fig: st.plotly_chart(map_fig, use_container_width=True)
            
            with c2:
                st.subheader("Global Trend")
                # Aggregate by year for trend line
                trend_df = analyzer.get_yearly_trends(df)
                trend_fig = viz.plot_trend(trend_df)
                if trend_fig: st.plotly_chart(trend_fig, use_container_width=True)
            
            st.subheader("Top Affected Countries")
            # Get top 15 countries
            top_df = analyzer.get_top_countries(df, n=15)
            top_fig = viz.plot_top_countries(top_df)
            if top_fig: st.plotly_chart(top_fig, use_container_width=True)

    # --- Tab 2: Data Management ---
    with tab2:
        st.header("Data Operations")
        
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("Update Data")
            if st.button("Fetch from WHO API", type="primary"):
                with st.spinner("Updating..."):
                    try:
                        resp = requests.post(f"{API_URL}/update")
                        if resp.status_code == 200:
                            st.success(f"Updated {resp.json().get('records')} records.")
                            time.sleep(1)
                            st.rerun()
                        else:
                            st.error("Update failed.")
                    except Exception as e:
                        st.error(f"Error: {e}")
        
        with c2:
            st.subheader("Clear Data")
            if st.button("Clear Database"):
                try:
                    requests.delete(f"{API_URL}/clear")
                    st.success("Database cleared.")
                    time.sleep(1)
                    st.rerun()
                except Exception as e:
                    st.error(f"Error: {e}")

        st.markdown("---")
        st.subheader("Manage Records (CRUD)")
        
        crud1, crud2, crud3 = st.tabs(["Add", "Update", "Delete"])
        
        with crud1:
            with st.form("add_form"):
                cc = st.text_input("Country Code (ISO3)", max_chars=3).upper()
                cn = st.text_input("Country Name")
                yr = st.number_input("Year", 2000, 2100, 2023)
                rt = st.number_input("Rate", 0.0)
                if st.form_submit_button("Add Record"):
                    payload = {"country": cc, "country_name": cn, "year": yr, "rate": rt}
                    requests.post(f"{API_URL}/record", json=payload)
                    st.success("Record added.")
                    time.sleep(1)
                    st.rerun()

        with crud2:
            uid = st.number_input("ID to Update", min_value=1)
            urt = st.number_input("New Rate", 0.0)
            if st.button("Update Record"):
                requests.put(f"{API_URL}/record/{uid}", json={"rate": urt})
                st.success("Record updated.")
                time.sleep(1)
                st.rerun()

        with crud3:
            did = st.number_input("ID to Delete", min_value=1)
            if st.button("Delete Record"):
                requests.delete(f"{API_URL}/record/{did}")
                st.success("Record deleted.")
                time.sleep(1)
                st.rerun()
        st.markdown("---")
        with st.expander("View Data"):
            # Reorder columns to ensure 'id' is first if it exists
            if not df.empty and 'id' in df.columns:
                cols = ['id'] + [c for c in df.columns if c != 'id']
                df_display = df[cols]
            else:
                df_display = df

            st.dataframe(df_display, use_container_width=True, hide_index=True)
            
            col_ex1, col_ex2 = st.columns(2)
            with col_ex1:
                if not df.empty:
                    st.download_button("Download Filtered Data (CSV)", df.to_csv(index=False), "data.csv", "text/csv")
            
            with col_ex2:
                if not df.empty:
                    # Generate summary stats for download
                    summary_stats = analyzer.get_summary_stats(df)
                    summary_df = pd.DataFrame([summary_stats])
                    st.download_button("Download Summary Stats (CSV)", summary_df.to_csv(index=False), "summary_stats.csv", "text/csv")

    # --- Tab 3: About ---
    # --- Tab 3: About ---
    with tab3:
        st.markdown("""
        **Global Disease Outbreak Dashboard**
        
        Visualizing **Measles** reported cases using WHO OData API.
        
        **Tech Stack:**
        - **Backend**: Flask
        - **Frontend**: Streamlit
        - **Database**: SQLite
        - **Visualization**: Plotly
        """)

if __name__ == "__main__":
    main()
