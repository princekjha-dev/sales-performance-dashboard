"""
SQL Database Connection Module
Handles connections to SQL Server, MySQL, PostgreSQL, etc.
"""

import logging
import os
from sqlalchemy import create_engine, text
from sqlalchemy.pool import QueuePool
import pandas as pd
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

logger = logging.getLogger(__name__)


class SQLDatabase:
    """Manages database connections and queries."""
    
    def __init__(self, db_type='mssql', server=None, database=None, username=None, password=None):
        """
        Initialize database connection.
        
        Parameters:
        -----------
        db_type : str
            Database type: 'mssql', 'mysql', 'postgresql'
        server : str
            Database server address
        database : str
            Database name
        username : str
            Username for authentication
        password : str
            Password for authentication
        """
        self.db_type = db_type
        self.server = server or os.getenv('DB_SERVER')
        self.database = database or os.getenv('DB_NAME')
        self.username = username or os.getenv('DB_USER')
        self.password = password or os.getenv('DB_PASSWORD')
        self.engine = None
        
    def connect(self):
        """Establish database connection."""
        try:
            if self.db_type == 'mssql':
                connection_string = f"mssql+pyodbc://{self.username}:{self.password}@{self.server}/{self.database}?driver=ODBC+Driver+17+for+SQL+Server"
            elif self.db_type == 'mysql':
                connection_string = f"mysql+pymysql://{self.username}:{self.password}@{self.server}/{self.database}"
            elif self.db_type == 'postgresql':
                connection_string = f"postgresql+psycopg2://{self.username}:{self.password}@{self.server}/{self.database}"
            else:
                raise ValueError(f"Unsupported database type: {self.db_type}")
            
            self.engine = create_engine(
                connection_string,
                poolclass=QueuePool,
                pool_size=5,
                max_overflow=10,
                echo=False
            )
            logger.info(f"Connected to {self.db_type} database: {self.database}")
            return True
        except Exception as e:
            logger.error(f"Database connection failed: {e}")
            return False
    
    def query_to_dataframe(self, query):
        """Execute SQL query and return as pandas DataFrame."""
        try:
            with self.engine.connect() as connection:
                df = pd.read_sql(text(query), connection)
                logger.info(f"Query executed successfully. Rows: {len(df)}")
                return df
        except Exception as e:
            logger.error(f"Query execution failed: {e}")
            return None
    
    def execute_query(self, query):
        """Execute SQL query without returning results."""
        try:
            with self.engine.connect() as connection:
                connection.execute(text(query))
                connection.commit()
                logger.info("Query executed successfully")
                return True
        except Exception as e:
            logger.error(f"Query execution failed: {e}")
            return False
    
    def export_to_csv(self, query, output_file):
        """Export query results to CSV."""
        df = self.query_to_dataframe(query)
        if df is not None:
            df.to_csv(output_file, index=False)
            logger.info(f"Data exported to {output_file}")
            return True
        return False
    
    def close(self):
        """Close database connection."""
        if self.engine:
            self.engine.dispose()
            logger.info("Database connection closed")


# Example usage
if __name__ == "__main__":
    db = SQLDatabase(
        db_type='mssql',
        server='YOUR_SERVER',
        database='YOUR_DATABASE',
        username='YOUR_USERNAME',
        password='YOUR_PASSWORD'
    )
    
    if db.connect():
        # Example query
        query = "SELECT TOP 10 * FROM Sales"
        df = db.query_to_dataframe(query)
        print(df.head())
        db.close()
