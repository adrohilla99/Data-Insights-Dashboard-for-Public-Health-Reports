import pytest
from unittest.mock import patch, MagicMock
from src.app import fetch_api_data

@patch('requests.get')
def test_fetch_api_data_success(mock_get):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = [{'id': 1}]
    
    data = fetch_api_data('/test')
    assert data == [{'id': 1}]

@patch('requests.get')
def test_fetch_api_data_failure(mock_get):
    mock_get.return_value.status_code = 500
    
    data = fetch_api_data('/test')
    assert data == []

@patch('requests.get')
def test_fetch_api_data_exception(mock_get):
    mock_get.side_effect = Exception("Connection error")
    
    data = fetch_api_data('/test')
    assert data == []

@patch('requests.get')
def test_fetch_metadata(mock_get):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {'min_year': 2000, 'max_year': 2020, 'countries': ['A']}
    
    from src.app import fetch_metadata
    data = fetch_metadata()
    assert data['min_year'] == 2000
