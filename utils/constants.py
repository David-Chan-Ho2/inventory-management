import os

# Current directory
current_directory = os.getcwd()

# files directory
files_directory = os.path.join(current_directory, "files")

# Database
# Database name
DB_NAME = "ims"
# Database host
DB_HOST = "localhost"
# Database username
DB_USER = ""
# Database password
DB_PASS = ""

# Schema
SQL_SCHEMA = os.path.join(files_directory, "db.sql") 

# Seed csv
SEED_FILE = os.path.join(files_directory, "sales_data.csv") 
