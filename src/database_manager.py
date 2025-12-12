import sqlite3
import pandas as pd
from src.logger import setup_logger

class DatabaseManager:
    """Handles database operations (SRP)."""
    
    def __init__(self, db_name="health_data.db"):
        self.db_name = db_name
        self.logger = setup_logger("DatabaseManager")
        self._init_db()

    def _init_db(self):
        """Initialize the database schema."""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS disease_data (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    country TEXT,
                    country_name TEXT,
                    rate REAL,
                    year INTEGER
                )
            ''')
            conn.commit()
            conn.close()
        except Exception as e:
            self.logger.error(f"DB Init Error: {e}")

    def save_data(self, df: pd.DataFrame) -> None:
        """Save DataFrame to database (Replace existing data but keep schema)."""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            # Check if table exists and has the correct schema (id column)
            cursor.execute("PRAGMA table_info(disease_data)")
            columns = [info[1] for info in cursor.fetchall()]
            
            if 'id' not in columns:
                self.logger.warning("Table schema incorrect (missing id). Recreating table.")
                cursor.execute("DROP TABLE IF EXISTS disease_data")
                conn.commit()
                conn.close()
                self._init_db()
                conn = sqlite3.connect(self.db_name)
                cursor = conn.cursor()
            
            # Clear existing data
            cursor.execute("DELETE FROM disease_data")
            
            # Reset Auto-Increment Counter
            try:
                cursor.execute("DELETE FROM sqlite_sequence WHERE name='disease_data'")
            except Exception:
                pass 

            conn.commit()
            
            # Append new data
            df.to_sql('disease_data', conn, if_exists='append', index=False)
            
            conn.close()
            self.logger.info(f"Saved {len(df)} records to DB.")
        except Exception as e:
            self.logger.error(f"DB Save Error: {e}")

    def read_data(self) -> pd.DataFrame:
        """Read all data from database."""
        try:
            conn = sqlite3.connect(self.db_name)
            df = pd.read_sql_query("SELECT * FROM disease_data", conn)
            conn.close()
            return df
        except Exception as e:
            self.logger.error(f"DB Read Error: {e}")
            return pd.DataFrame()

    def clear_data(self) -> bool:
        """Clear all data from the database."""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            cursor.execute("DELETE FROM disease_data")
            try:
                cursor.execute("DELETE FROM sqlite_sequence WHERE name='disease_data'")
            except Exception:
                pass
            conn.commit()
            conn.close()
            self.logger.info("Database cleared.")
            return True
        except Exception as e:
            self.logger.error(f"DB Clear Error: {e}")
            return False

    def add_record(self, record: dict) -> int | None:
        """Add a single record to the database."""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO disease_data (country, country_name, year, rate)
                VALUES (?, ?, ?, ?)
            ''', (record.get('country'), record.get('country_name'), record.get('year'), record.get('rate')))
            conn.commit()
            record_id = cursor.lastrowid
            conn.close()
            self.logger.info(f"Added record ID: {record_id}")
            return record_id
        except Exception as e:
            self.logger.error(f"DB Add Error: {e}")
            return None

    def update_record(self, record_id: int, updates: dict) -> bool:
        """Update a record by ID."""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            fields = []
            values = []
            for key, value in updates.items():
                fields.append(f"{key} = ?")
                values.append(value)
            
            values.append(record_id)
            query = f"UPDATE disease_data SET {', '.join(fields)} WHERE id = ?"
            
            cursor.execute(query, tuple(values))
            conn.commit()
            rows_affected = cursor.rowcount
            conn.close()
            
            if rows_affected > 0:
                self.logger.info(f"Updated record ID: {record_id}")
                return True
            return False
        except Exception as e:
            self.logger.error(f"DB Update Error: {e}")
            return False

    def delete_record(self, record_id: int) -> bool:
        """Delete a record by ID."""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            cursor.execute("DELETE FROM disease_data WHERE id = ?", (record_id,))
            conn.commit()
            rows_affected = cursor.rowcount
            conn.close()
            
            if rows_affected > 0:
                self.logger.info(f"Deleted record ID: {record_id}")
                return True
            return False
        except Exception as e:
            self.logger.error(f"DB Delete Error: {e}")
            return False
