import pytest
import pandas as pd
from src.analyzer import Analyzer

@pytest.fixture
def sample_data():
    data = {
        'country': ['AFG', 'ALB', 'DZA', 'AFG', 'ALB'],
        'country_name': ['Afghanistan', 'Albania', 'Algeria', 'Afghanistan', 'Albania'],
        'year': [2020, 2020, 2020, 2021, 2021],
        'rate': [10.5, 5.0, 2.0, 12.0, 4.5]
    }
    return pd.DataFrame(data)

def test_get_summary_stats(sample_data):
    analyzer = Analyzer()
    stats = analyzer.get_summary_stats(sample_data)
    
    assert stats['total_records'] == 5
    assert stats['mean_rate'] == 6.8
    assert stats['max_rate'] == 12.0
    assert stats['min_rate'] == 2.0

def test_get_top_countries(sample_data):
    analyzer = Analyzer()
    top = analyzer.get_top_countries(sample_data, n=2)
    
    assert len(top) == 2
    assert top.iloc[0]['country_name'] == 'Afghanistan'
    # Afghanistan avg: (10.5 + 12.0) / 2 = 11.25
    # Albania avg: (5.0 + 4.5) / 2 = 4.75
    # Algeria avg: 2.0

def test_get_yearly_trends(sample_data):
    analyzer = Analyzer()
    trends = analyzer.get_yearly_trends(sample_data)
    
    assert len(trends) == 2
    assert 2020 in trends['year'].values
    assert 2021 in trends['year'].values
    
    # 2020 avg: (10.5 + 5.0 + 2.0) / 3 = 5.833...
    # 2021 avg: (12.0 + 4.5) / 2 = 8.25
    
    val_2021 = trends[trends['year'] == 2021]['rate'].values[0]
    assert val_2021 == 8.25

def test_empty_dataframe():
    analyzer = Analyzer()
    empty_df = pd.DataFrame()
    stats = analyzer.get_summary_stats(empty_df)
    assert stats == {}
    
    top = analyzer.get_top_countries(empty_df)
    assert top.empty
    
    trends = analyzer.get_yearly_trends(empty_df)
    assert trends.empty
