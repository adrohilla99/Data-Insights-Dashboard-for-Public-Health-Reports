import pytest
import pandas as pd
import plotly.graph_objs as go
from src.visualizer import Visualizer

@pytest.fixture
def sample_data():
    data = {
        'country': ['AFG', 'ALB', 'DZA', 'AFG', 'ALB'],
        'country_name': ['Afghanistan', 'Albania', 'Algeria', 'Afghanistan', 'Albania'],
        'year': [2020, 2020, 2020, 2021, 2021],
        'rate': [10.5, 5.0, 2.0, 12.0, 4.5]
    }
    return pd.DataFrame(data)

def test_plot_trend(sample_data):
    viz = Visualizer()
    fig = viz.plot_trend(sample_data)
    assert isinstance(fig, go.Figure)
    assert len(fig.data) > 0
    assert fig.layout.title.text == "Global Average Cases Trend"

def test_plot_top_countries(sample_data):
    viz = Visualizer()
    fig = viz.plot_top_countries(sample_data)
    assert isinstance(fig, go.Figure)
    assert len(fig.data) > 0
    assert fig.layout.title.text == "Top Countries by Reported Cases"

def test_plot_choropleth(sample_data):
    viz = Visualizer()
    fig = viz.plot_choropleth(sample_data)
    assert isinstance(fig, go.Figure)
    assert len(fig.data) > 0
    assert fig.layout.title.text == "Global Disease Spread Over Time"

def test_empty_dataframe():
    viz = Visualizer()
    empty_df = pd.DataFrame()
    
    assert viz.plot_trend(empty_df) is None
    assert viz.plot_top_countries(empty_df) is None
    assert viz.plot_choropleth(empty_df) is None
