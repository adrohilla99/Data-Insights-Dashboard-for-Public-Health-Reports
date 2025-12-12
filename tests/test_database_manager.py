import pytest
import pandas as pd
import sqlite3
import os
from src.database_manager import DatabaseManager

TEST_DB = "test_health_data.db"

@pytest.fixture
def db_manager():
    """Fixture to create and teardown test database."""
    manager = DatabaseManager(TEST_DB)
    yield manager
    # Teardown
    if os.path.exists(TEST_DB):
        os.remove(TEST_DB)

def test_init_db(db_manager):
    """Test database initialization."""
    conn = sqlite3.connect(TEST_DB)
    cursor = conn.cursor()
    cursor.execute("PRAGMA table_info(disease_data)")
    columns = [info[1] for info in cursor.fetchall()]
    conn.close()
    
    assert "id" in columns
    assert "country" in columns
    assert "rate" in columns

def test_save_and_read_data(db_manager):
    """Test saving and reading data."""
    df = pd.DataFrame({
        "country": ["GBR", "FRA"],
        "country_name": ["United Kingdom", "France"],
        "year": [2023, 2023],
        "rate": [10.5, 20.0]
    })
    
    db_manager.save_data(df)
    
    read_df = db_manager.read_data()
    assert not read_df.empty
    assert len(read_df) == 2
    assert "id" in read_df.columns

def test_add_record(db_manager):
    """Test adding a single record."""
    record = {
        "country": "USA",
        "country_name": "United States",
        "year": 2023,
        "rate": 5.5
    }
    
    record_id = db_manager.add_record(record)
    assert record_id is not None
    
    df = db_manager.read_data()
    assert len(df) == 1
    assert df.iloc[0]['country'] == "USA"

def test_update_record(db_manager):
    """Test updating a record."""
    record = {"country": "USA", "country_name": "USA", "year": 2023, "rate": 5.5}
    record_id = db_manager.add_record(record)
    
    success = db_manager.update_record(record_id, {"rate": 10.0})
    assert success
    
    df = db_manager.read_data()
    assert df.iloc[0]['rate'] == 10.0

def test_delete_record(db_manager):
    """Test deleting a record."""
    record = {"country": "USA", "country_name": "USA", "year": 2023, "rate": 5.5}
    record_id = db_manager.add_record(record)
    
    success = db_manager.delete_record(record_id)
    assert success
    
    df = db_manager.read_data()
    assert df.empty
