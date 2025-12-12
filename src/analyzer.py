import pandas as pd
from src.logger import setup_logger

class Analyzer:
    """Handles data analysis and statistics (SRP)."""
    
    def __init__(self):
        self.logger = setup_logger("Analyzer")

    def get_summary_stats(self, df: pd.DataFrame) -> dict:
        """Calculate summary statistics."""
        if df.empty:
            return {}
        
        try:
            stats = {
                'total_records': len(df),
                'mean_rate': df['rate'].mean(),
                'max_rate': df['rate'].max(),
                'min_rate': df['rate'].min(),
                'countries_count': df['country'].nunique(),
                'years_covered': f"{df['year'].min()}-{df['year'].max()}"
            }
            return stats
        except Exception as e:
            self.logger.error(f"Error calculating stats: {e}")
            return {}

    def get_top_countries(self, df: pd.DataFrame, n: int = 5) -> pd.DataFrame:
        """Get top n countries by average rate."""
        if df.empty:
            return pd.DataFrame()
        
        try:
            # Group by country and calculate mean rate
            top = df.groupby(['country', 'country_name'])['rate'].mean().reset_index()
            top = top.sort_values('rate', ascending=False).head(n)
            return top
        except Exception as e:
            self.logger.error(f"Error getting top countries: {e}")
            return pd.DataFrame()

    def get_yearly_trends(self, df: pd.DataFrame) -> pd.DataFrame:
        """Calculate average rate per year."""
        if df.empty:
            return pd.DataFrame()
        
        try:
            trends = df.groupby('year')['rate'].mean().reset_index()
            return trends
        except Exception as e:
            self.logger.error(f"Error calculating trends: {e}")
            return pd.DataFrame()
