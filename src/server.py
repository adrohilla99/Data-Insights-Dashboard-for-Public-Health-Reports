import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from flask import Flask, jsonify
from src.database_manager import DatabaseManager
from src.data_loader import APIDataLoader
from src.data_processor import DataProcessor
from src.analyzer import Analyzer
from src.logger import setup_logger

API_URL = "https://ghoapi.azureedge.net/api/WHS3_62"

def create_app() -> Flask:
    app = Flask(__name__)
    logger = setup_logger("Server")
    
    @app.route('/api/data', methods=['GET'])
    def get_data():
        try:
            db = DatabaseManager()
            df = db.read_data()
            return jsonify(df.to_dict(orient='records'))
        except Exception as e:
            logger.error(f"Error getting data: {e}")
            return jsonify({'error': str(e)}), 500

    @app.route('/api/stats', methods=['GET'])
    def get_stats():
        try:
            db = DatabaseManager()
            df = db.read_data()
            analyzer = Analyzer()
            stats = analyzer.get_summary_stats(df)
            return jsonify(stats)
        except Exception as e:
            logger.error(f"Error getting stats: {e}")
            return jsonify({'error': str(e)}), 500

    @app.route('/api/update', methods=['POST'])
    def update_data():
        try:
            loader = APIDataLoader(API_URL)
            raw_data = loader.load_data()
            
            processor = DataProcessor()
            clean_df = processor.process(raw_data)
            
            db = DatabaseManager()
            db.save_data(clean_df)
            
            return jsonify({'status': 'success', 'records': len(clean_df)})
        except Exception as e:
            logger.error(f"Error updating data: {e}")
            return jsonify({'error': str(e)}), 500

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
