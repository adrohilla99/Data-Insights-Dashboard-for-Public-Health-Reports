# Global Disease Outbreak Dashboard (Measles)

A full-stack data analytics dashboard designed to visualize and analyze **Measles Reported Cases** using real-time data from the **World Health Organization (WHO) OData API**. This project demonstrates a robust implementation of **SOLID principles**, **Test-Driven Development (TDD)**, and a decoupled **Client-Server Architecture**.

---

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
Task1_Refactored/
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
pytest tests/ -v
```

---

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/data` | Retrieve filtered dataset (JSON). |
| `GET` | `/api/stats` | Get summary statistics. |
| `POST` | `/api/update` | Trigger WHO API fetch and DB update. |

---

## License
This project is part of the PAI Assessment (Warwick Study).
