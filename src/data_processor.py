import pandas as pd
import pycountry
from src.logger import setup_logger

class DataProcessor:
    """Handles data cleaning and structuring (SRP)."""
    
    def __init__(self):
        self.logger = setup_logger("DataProcessor")

    def get_country_name(self, code: str) -> str:
        """Map ISO 3-letter code to full country name."""
        try:
            country = pycountry.countries.get(alpha_3=code)
            return country.name if country else code
        except Exception:
            return code

    def process(self, raw_data: list) -> pd.DataFrame:
        """
        Cleans and structures the raw data using native Python structures.
        Expected raw_data format: List of dicts from WHO API.
        """
        self.logger.info("Processing raw data...")
        
        if not raw_data or not isinstance(raw_data, list):
            self.logger.warning("Invalid raw data format.")
            return pd.DataFrame()

        cleaned_records = []
        country_cache = {}
        required_keys = {'SpatialDim', 'TimeDim', 'NumericValue', 'SpatialDimType'}
        
        for record in raw_data:
            if not required_keys.issubset(record.keys()):
                continue
            
            if record['SpatialDimType'] != 'COUNTRY':
                continue

            c_code = record['SpatialDim']
            year_val = record['TimeDim']
            rate_val = record['NumericValue']
            
            try:
                year = int(year_val)
                rate = float(rate_val)
            except (ValueError, TypeError):
                continue
            
            if year > 2025 or rate < 0:
                continue

            if c_code not in country_cache:
                country_cache[c_code] = self.get_country_name(c_code)
            
            country_name = country_cache[c_code]
            
            clean_record = {
                'country': c_code,
                'country_name': country_name,
                'year': year,
                'rate': rate
            }
            
            cleaned_records.append(clean_record)
            
        self.logger.info(f"Processed {len(cleaned_records)} valid records.")
        
        if not cleaned_records:
            return pd.DataFrame(columns=['country', 'country_name', 'year', 'rate'])
            
        return pd.DataFrame(cleaned_records)
