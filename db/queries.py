import utils.constants as constants

# Create database
CREATE_DB = f"CREATE DATABASE IF NOT EXISTS {constants.DB_NAME}"
# Use database
USE_DB = f"USE {constants.DB_NAME}"
# Get Tables
GET_TABLES = "SHOW TABLES"
# Drop database
DROP_DATABASE = f"DROP DATABASE IF EXISTS {constants.DB_NAME}"
# Total the number of records within a table
TOTAL_RECORDS = """
    SELECT COUNT(*)
    FROM {}
"""
# Sum record's field
SUM_RECORDS = """
    SELECT SUM({}) as total
    FROM {}
"""
# Get records from a table
GET_RECORDS = """
    SELECT * 
    FROM {}
"""
# Get records from a table by inventory inventory
GET_ORDER_ITEM_INV_ID = """
    SELECT * 
    FROM orderitem
    WHERE inventory_id = '{}'
"""
# Offset and limit number of records for pagination
OFFSET_RECORD = """
    LIMIT 10 
    OFFSET {}
"""
# Get a record by its id
GET_RECORD = """
    SELECT * 
    FROM {} 
    WHERE {}_id={}
"""
# Create record
CREATE_RECORD = """
    INSERT INTO {} ({})
    VALUES ({})
"""
# Get columns from a table
GET_COLUMNS = """
    SHOW COLUMNS 
    FROM {}.{}
"""
# Delete record
DELETE_RECORD = """
    DELETE FROM {} 
    WHERE {}_id='{}'
"""
# Update record by its id
UPDATE_RECORD = """
    UPDATE {}
    SET {}
    WHERE {}_id = '{}'
"""
# Get sum of product's field
SUM_BY_PRODUCT = """
    SELECT DISTINCT inventory_id, SUM({}) as total 
    FROM {}
    GROUP BY inventory_id 
"""
# Check if record exists
RECORD_EXISTS = """
    SELECT EXISTS(
        SELECT * 
        FROM {} 
        WHERE {}_id = '{}'
    ) AS result
"""
# Sales by date
SALES_BY_DATE = """
    SELECT DISTINCT 
        DATE(date_ordered) as date_ordered, 
        SUM(price) as total 
    FROM orders 
    GROUP BY date_ordered
"""
