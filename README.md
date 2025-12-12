# Global Disease Outbreak Dashboard (Measles)

A full-stack data analytics dashboard designed to visualize and analyze **Measles Reported Cases** using real-time data from the **World Health Organization (WHO) OData API**. This project demonstrates a robust implementation of **SOLID principles**, **Test-Driven Development (TDD)**, and a decoupled **Client-Server Architecture**.

---

## Key Features

-   **Full-Stack Architecture**: Decoupled Backend (Flask REST API) and Frontend (Streamlit).
-   **Real-Time Data Ingestion**: Automated fetching and cleaning of WHO indicator `WHS3_62` (Measles).
-   **Interactive Visualizations**:
    -   **Choropleth Maps**: Global geographic spread of cases.
    -   **Trend Analysis**: Time-series tracking of outbreaks.
    -   **Comparative Stats**: Top affected countries, Min/Max rates, and summary metrics.
-   **Data Export**:
    -   Download filtered datasets as CSV.
    -   Download summary statistics as CSV.
-   **Engineering Best Practices**:
    -   **TDD**: Comprehensive test suite using `pytest`.
    -   **SOLID**: Modular design with dependency injection and single-responsibility classes.
    -   **CRUD Operations**: SQLite database management via API endpoints.

---

## REST API & CRUD Operations

The backend exposes a comprehensive REST API for data management, enabling full Create, Read, Update, and Delete (CRUD) capabilities:

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/data` | Retrieve filtered dataset. Supports `start_year`, `end_year`, and `countries` query parameters. |
| `GET` | `/api/stats` | Get summary statistics (Total Cases, Avg Rate, Min/Max Rate). |
| `POST` | `/api/update` | Trigger data ingestion from WHO API. |
| `POST` | `/api/record` | **Create**: Add a new manual record. |
| `PUT` | `/api/record/<id>` | **Update**: Modify an existing record by ID. |
| `DELETE` | `/api/record/<id>` | **Delete**: Remove a record by ID. |
| `DELETE` | `/api/clear` | Clear all data from the database. |

---

## Dashboard Features

### 1. Data Filtering & Sorting
-   **Sidebar Filters**: Users can filter data by **Year Range** and **Specific Countries**. These filters are applied server-side via the `/api/data` endpoint to ensure efficient data retrieval.
-   **Interactive Sorting**: The "View Data" table allows users to sort by any column (ID, Year, Country, Rate) simply by clicking the column headers.

### 2. Visualizations
-   **Geographic Spread**: Interactive Choropleth map showing the density of measles cases globally.
-   **Global Trend**: Time-series line chart tracking the total reported cases over the selected period.
-   **Top Affected Countries**: Bar chart highlighting the top 15 countries with the highest reported rates.

---

## Tech Stack

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Backend** | ![Flask](https://img.shields.io/badge/Flask-000000?style=flat&logo=flask&logoColor=white) | REST API for data serving and management. |
| **Frontend** | ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white) | Interactive dashboard UI. |
| **Database** | ![SQLite](https://img.shields.io/badge/SQLite-07405E?style=flat&logo=sqlite&logoColor=white) | Lightweight relational database. |
| **Testing** | ![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=flat&logo=pytest&logoColor=white) | Unit and integration testing. |
| **Viz** | ![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat&logo=plotly&logoColor=white) | Advanced interactive charting. |

---

## Project Structure

```bash
PAI_TASK1/
├── src/
│   ├── analyzer.py          # Statistical analysis logic
│   ├── app.py               # Streamlit Frontend Application
│   ├── data_loader.py       # WHO API integration (DIP compliant)
│   ├── data_processor.py    # Data cleaning & transformation
│   ├── database_manager.py  # SQLite CRUD operations
│   ├── logger.py            # Centralized logging
│   ├── server.py            # Flask Backend API
│   └── visualizer.py        # Plotly figure generation
├── tests/
│   ├── test_analyzer.py
│   ├── test_data_loader.py
│   ├── test_data_processor.py
│   ├── test_database_manager.py
│   ├── test_server.py
│   ├── test_ui.py
│   └── test_visualizer.py
├── health_data.db           # SQLite Database (Auto-generated)
├── requirements.txt         # Project dependencies
└── README.md                # Project Documentation
```

---

## Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/adrohilla99/Task1-Data-Insights-Dashboard-for-Public-Health-Reports-PAI-WM9QF-15.git
cd Task1-Data-Insights-Dashboard-for-Public-Health-Reports-PAI-WM9QF-15
```

### 2. Install Dependencies
Ensure you have Python 3.10+ installed.
```bash
pip install -r requirements.txt
```

### 3. Run the Application
You need to run the Backend and Frontend in separate terminals.

**Terminal 1: Start Backend (Flask)**
```bash
python src/server.py
# Server runs at http://localhost:5000
```

**Terminal 2: Start Frontend (Streamlit)**
```bash
streamlit run src/app.py
# Dashboard opens at http://localhost:8501
```

---

## Test-Driven Development (TDD)
This project strictly followed TDD cycles:
1.  **Red**: Write a failing test for a specific module (e.g., `test_data_loader.py`).
2.  **Green**: Implement the minimal code to pass the test.
3.  **Refactor**: Optimize code while ensuring tests remain green.

To run the test suite:
```bash
pytest tests/
```
