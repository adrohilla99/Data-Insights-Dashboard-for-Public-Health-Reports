# Global Disease Outbreak Dashboard (Measles)

A full-stack data analytics dashboard designed to visualize and analyze **Measles Reported Cases** using real-time data from the **World Health Organization (WHO) OData API**. This project demonstrates a robust implementation of **SOLID principles**, **Test-Driven Development (TDD)**, and a decoupled **Client-Server Architecture**.

## Key Features

-   **Full-Stack Architecture**: Decoupled Backend (Flask REST API) and Frontend (Streamlit).
-   **Real-Time Data Ingestion**: Automated fetching and cleaning of WHO indicator `WHS3_62` (Measles).
-   **Interactive Visualizations**:
    -   **Choropleth Maps**: Global geographic spread of cases.
    -   **Trend Analysis**: Time-series tracking of outbreaks.
    -   **Comparative Stats**: Top affected countries and summary metrics.
-   **Engineering Best Practices**:
    -   **TDD**: Comprehensive test suite using `pytest` (Data Loader, Processor, Database).
    -   **SOLID**: Modular design with dependency injection and single-responsibility classes.
    -   **CRUD Operations**: SQLite database management via API endpoints.

## Tech Stack

-   **Backend**: Flask
-   **Frontend**: Streamlit
-   **Database**: SQLite
-   **Testing**: Pytest
-   **Viz**: Plotly

## Installation & Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Application
**Terminal 1: Start Backend (Flask)**
```bash
python server.py
```

**Terminal 2: Start Frontend (Streamlit)**
```bash
streamlit run app.py
```

## Test-Driven Development (TDD)
To run the test suite:
```bash
pytest tests/ -v
```
