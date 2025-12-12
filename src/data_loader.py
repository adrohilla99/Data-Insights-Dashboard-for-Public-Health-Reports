from abc import ABC, abstractmethod
import requests
from src.logger import setup_logger

class DataLoader(ABC):
    """Abstract Base Class for Data Loading (DIP/OCP)."""
    
    def __init__(self, source):
        self.source = source
        self.logger = setup_logger(self.__class__.__name__)

    @abstractmethod
    def load_data(self):
        pass

class APIDataLoader(DataLoader):
    """Loads data from a public API."""
    
    def load_data(self) -> list:
        self.logger.info(f"Fetching data from API: {self.source}")
        try:
            response = requests.get(self.source)
            response.raise_for_status()
            data = response.json()
            return data.get('value', [])
        except Exception as e:
            self.logger.error(f"Error fetching API data: {e}")
            return []
