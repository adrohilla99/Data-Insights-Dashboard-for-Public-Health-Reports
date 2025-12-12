import pytest
import pandas as pd
from src.data_processor import DataProcessor

def test_process_valid_data():
    """Test processing of valid raw data."""
    processor = DataProcessor()
    raw_data = [
        {
            "SpatialDim": "GBR",
            "TimeDim": 2023,
            "NumericValue": "150.5",
            "SpatialDimType": "COUNTRY"
        },
        {
            "SpatialDim": "FRA",
            "TimeDim": 2022,
            "NumericValue": 100,
            "SpatialDimType": "COUNTRY"
        }
    ]
    
    df = processor.process(raw_data)
    
    assert not df.empty
    assert len(df) == 2
    assert "country_name" in df.columns
    assert df.iloc[0]['country'] == "GBR"
    assert df.iloc[0]['rate'] == 150.5

def test_process_invalid_data():
    """Test filtering of invalid data."""
    processor = DataProcessor()
    raw_data = [
        {"SpatialDim": "GBR", "TimeDim": 2023}, # Missing keys
        {"SpatialDim": "GBR", "TimeDim": 2030, "NumericValue": 10, "SpatialDimType": "COUNTRY"}, # Future year
        {"SpatialDim": "REGION", "TimeDim": 2023, "NumericValue": 10, "SpatialDimType": "REGION"} # Not a country
    ]
    
    df = processor.process(raw_data)
    assert df.empty

def test_get_country_name():
    """Test country code to name mapping."""
    processor = DataProcessor()
    assert processor.get_country_name("GBR") == "United Kingdom"
    assert processor.get_country_name("XYZ") == "XYZ" # Invalid code returns code
