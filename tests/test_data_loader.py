import pytest
from unittest.mock import patch, MagicMock
from src.data_loader import APIDataLoader

def test_load_data_success():
    """Test successful data fetching from API."""
    mock_url = "http://fake-api.com/data"
    loader = APIDataLoader(mock_url)
    
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"value": [{"id": 1, "data": "test"}]}
    
    with patch('requests.get', return_value=mock_response) as mock_get:
        data = loader.load_data()
        
        mock_get.assert_called_once_with(mock_url)
        assert len(data) == 1
        assert data[0]['id'] == 1

def test_load_data_failure():
    """Test API failure handling."""
    mock_url = "http://fake-api.com/data"
    loader = APIDataLoader(mock_url)
    
    with patch('requests.get', side_effect=Exception("Connection Error")):
        data = loader.load_data()
        assert data == []
