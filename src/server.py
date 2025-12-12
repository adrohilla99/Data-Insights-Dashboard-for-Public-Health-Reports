import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from flask import Flask, jsonify, request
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
            
            if df.empty:
                return jsonify([])

            # Apply filters
            start_year = request.args.get('start_year', type=int)
            end_year = request.args.get('end_year', type=int)
            countries = request.args.getlist('countries')

            # Ensure country_name exists
            if 'country_name' not in df.columns:
                df['country_name'] = df['country']

            # Filter by Year
            if start_year and end_year:
                df = df[(df['year'] >= start_year) & (df['year'] <= end_year)]

            # Filter by Country
            if countries:
                df = df[df['country_name'].isin(countries)]

            return jsonify(df.to_dict(orient='records'))
        except Exception as e:
            logger.error(f"Error getting data: {e}")
            return jsonify({'error': str(e)}), 500

    @app.route('/api/metadata', methods=['GET'])
    def get_metadata():
        """Get metadata for filters."""
        try:
            db = DatabaseManager()
            df = db.read_data()
            if df.empty:
                return jsonify({})
            
            if 'country_name' not in df.columns:
                df['country_name'] = df['country']
                
            metadata = {
                'min_year': int(df['year'].min()),
                'max_year': int(df['year'].max()),
                'countries': sorted(df['country_name'].unique().tolist())
            }
            return jsonify(metadata)
        except Exception as e:
            logger.error(f"Error getting metadata: {e}")
            return jsonify({'error': str(e)}), 500

    @app.route('/api/clear', methods=['DELETE'])
    def clear_data():
        """Clear the database."""
        try:
            db = DatabaseManager()
            if db.clear_data():
                return jsonify({"success": True})
            else:
                return jsonify({"success": False, "error": "Failed to clear DB"}), 500
        except Exception as e:
            logger.error(f"Error clearing data: {e}")
            return jsonify({'error': str(e)}), 500

    @app.route('/api/record', methods=['POST'])
    def add_record():
        """Add a new record."""
        try:
            db = DatabaseManager()
            data = request.json
            record_id = db.add_record(data)
            if record_id:
                return jsonify({"success": True, "id": record_id})
            return jsonify({"success": False, "error": "Failed to add record"}), 500
        except Exception as e:
            logger.error(f"Error adding record: {e}")
            return jsonify({'error': str(e)}), 500

    @app.route('/api/record/<int:record_id>', methods=['PUT'])
    def update_record(record_id):
        """Update an existing record."""
        try:
            db = DatabaseManager()
            data = request.json
            if db.update_record(record_id, data):
                return jsonify({"success": True})
            return jsonify({"success": False, "error": "Failed to update record"}), 500
        except Exception as e:
            logger.error(f"Error updating record: {e}")
            return jsonify({'error': str(e)}), 500

    @app.route('/api/record/<int:record_id>', methods=['DELETE'])
    def delete_record(record_id):
        """Delete a record."""
        try:
            db = DatabaseManager()
            if db.delete_record(record_id):
                return jsonify({"success": True})
            return jsonify({"success": False, "error": "Failed to delete record"}), 500
        except Exception as e:
            logger.error(f"Error deleting record: {e}")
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
