import pytest
import pandas as pd
from unittest.mock import MagicMock, patch
from src.server import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

@patch('src.server.DatabaseManager')
def test_get_data(MockDB, client):
    # Mock DB return
    mock_db = MockDB.return_value
    mock_db.read_data.return_value = pd.DataFrame({
        'country': ['AFG'], 'country_name': ['Afghanistan'], 'year': [2020], 'rate': [10.5]
    })
    
    response = client.get('/api/data')
    assert response.status_code == 200
    data = response.json
    assert len(data) == 1
    assert data[0]['country'] == 'AFG'

@patch('src.server.DatabaseManager')
@patch('src.server.Analyzer')
def test_get_stats(MockAnalyzer, MockDB, client):
    mock_db = MockDB.return_value
    mock_db.read_data.return_value = pd.DataFrame()
    
    mock_analyzer = MockAnalyzer.return_value
    mock_analyzer.get_summary_stats.return_value = {'mean_rate': 5.0}
    
    response = client.get('/api/stats')
    assert response.status_code == 200
    assert response.json['mean_rate'] == 5.0

@patch('src.server.APIDataLoader')
@patch('src.server.DataProcessor')
@patch('src.server.DatabaseManager')
def test_update_data(MockDB, MockProcessor, MockLoader, client):
    mock_loader = MockLoader.return_value
    mock_loader.load_data.return_value = [{'fact': 10}]
    
    mock_processor = MockProcessor.return_value
    mock_processor.process.return_value = pd.DataFrame({'a': [1]})
    
    mock_db = MockDB.return_value
    
    response = client.post('/api/update')
    assert response.status_code == 200
    assert response.json['status'] == 'success'
    
    mock_loader.load_data.assert_called_once()
    mock_processor.process.assert_called_once()
    mock_db.save_data.assert_called_once()

@patch('src.server.DatabaseManager')
def test_get_metadata(MockDB, client):
    mock_db = MockDB.return_value
    mock_db.read_data.return_value = pd.DataFrame({
        'country': ['AFG'], 'country_name': ['Afghanistan'], 'year': [2020], 'rate': [10.5]
    })
    
    response = client.get('/api/metadata')
    assert response.status_code == 200
    assert response.json['min_year'] == 2020
    assert response.json['max_year'] == 2020
    assert 'Afghanistan' in response.json['countries']

@patch('src.server.DatabaseManager')
def test_crud_operations(MockDB, client):
    mock_db = MockDB.return_value
    
    # Test Add
    mock_db.add_record.return_value = 1
    resp = client.post('/api/record', json={'country': 'TST'})
    assert resp.status_code == 200
    assert resp.json['id'] == 1
    
    # Test Update
    mock_db.update_record.return_value = True
    resp = client.put('/api/record/1', json={'rate': 50})
    assert resp.status_code == 200
    assert resp.json['success'] is True
    
    # Test Delete
    mock_db.delete_record.return_value = True
    resp = client.delete('/api/record/1')
    assert resp.status_code == 200
    assert resp.json['success'] is True

@patch('src.server.DatabaseManager')
def test_clear_data(MockDB, client):
    mock_db = MockDB.return_value
    mock_db.clear_data.return_value = True
    
    resp = client.delete('/api/clear')
    assert resp.status_code == 200
    assert resp.json['success'] is True
