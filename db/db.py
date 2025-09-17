import mysql.connector
import db.seed as seed
import utils.constants as constants
import db.queries as queries

class DBManager():
    """Database manager"""

    def __init__(self):
        # Database connection
        self.conn = mysql.connector.connect(
            host = constants.DB_HOST,
            username = constants.DB_USER,
            password = constants.DB_PASS
        )

        # Database cursor
        self.cursor = self.conn.cursor(dictionary=True)
        
        # Drop database if it exists.
        self.drop_db()
        
        # Create database
        self.create_db()
        
        # Use database
        self.use_db()

        # Create tables
        self.create_tables()
        
        # Seed data
        self.seed_db()

    def create_db(self):
        """Create Database"""
        # Create database
        self.cursor.execute(queries.CREATE_DB)
    
    def use_db(self):
        """USE ims"""
        # Use database
        self.cursor.execute(queries.USE_DB)
    
    def create_tables(self):
        """Create tables from sql file"""
        # Read from sql file
        with open(constants.SQL_SCHEMA, encoding="Latin-1") as f:
            sql = f.read()
        
        # Split sql queries
        statements = sql.split(';')

        # execute sql queries
        for statement in statements:
            self.cursor.execute(statement)
    
    def get_tables(self):
        """Return tables names
        Return: tables names
        """
        # Execute get tables
        self.cursor.execute(queries.GET_TABLES)
        # Return tables
        return [v for table in self.cursor.fetchall() for v in table.values()]
    
    def seed_db(self):
        """Seed database"""
        # Execute seed database
        seed.seed_db(self.cursor)
    
    def drop_db(self):
        """Drop database
        """
        # Close database
        self.cursor.execute(queries.DROP_DATABASE)
    
    def close_db(self):
        """Closes db"""
        # close connections
        self.cursor.close()
        self.conn.close()