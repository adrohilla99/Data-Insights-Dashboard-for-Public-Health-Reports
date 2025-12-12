import plotly.express as px
import pandas as pd
import plotly.graph_objs as go
from src.logger import setup_logger

class Visualizer:
    """Handles data visualization (SRP)."""
    
    def __init__(self):
        self.logger = setup_logger("Visualizer")

    def _validate_columns(self, df: pd.DataFrame, required: list) -> bool:
        """Check if required columns exist in DataFrame."""
        missing = [col for col in required if col not in df.columns]
        if missing:
            self.logger.error(f"Missing columns: {missing}")
            return False
        return True

    def plot_trend(self, df: pd.DataFrame) -> go.Figure | None:
        """Plot line chart for trends over time."""
        if df.empty or not self._validate_columns(df, ['year', 'rate']):
            return None
        try:
            # Aggregate if multiple entries per year exist to show a single trend line
            if df.duplicated(subset=['year']).any():
                df = df.groupby('year')['rate'].mean().reset_index()
            
            df = df.sort_values('year')
            fig = px.line(df, x='year', y='rate', title="Global Average Cases Trend",
                          labels={'rate': 'Reported Cases', 'year': 'Year'})
            return fig
        except Exception as e:
            self.logger.error(f"Error plotting trend: {e}")
            return None

    def plot_top_countries(self, df: pd.DataFrame) -> go.Figure | None:
        """Plot bar chart for top countries."""
        if df.empty or not self._validate_columns(df, ['rate']):
            return None
        try:
            x_col = 'country_name' if 'country_name' in df.columns else 'country'
            fig = px.bar(df, x=x_col, y='rate', title="Top Countries by Reported Cases",
                         labels={'rate': 'Reported Cases', x_col: 'Country'},
                         color='rate', color_continuous_scale='Viridis')
            return fig
        except Exception as e:
            self.logger.error(f"Error plotting top countries: {e}")
            return None

    def plot_choropleth(self, df: pd.DataFrame) -> go.Figure | None:
        """Plot world map."""
        if df.empty or not self._validate_columns(df, ['country', 'rate', 'year']):
            return None
        try:
            df = df.sort_values('year')
            fig = px.choropleth(df, locations="country", color="rate", 
                                hover_name="country_name" if "country_name" in df.columns else "country",
                                animation_frame="year",
                                color_continuous_scale=px.colors.sequential.Plasma,
                                title="Global Disease Spread Over Time")
            fig.update_layout(geo=dict(showframe=False, showcoastlines=False, projection_type='equirectangular'))
            return fig
        except Exception as e:
            self.logger.error(f"Error plotting choropleth: {e}")
            return None
