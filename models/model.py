import utils.constants as constants
import db.queries as queries

class Model():
    """Model contains table specific methods
    Keyword arguments:
    db -- the database
    """
    
    def __init__(self, db):
        self.cursor = db.cursor
        self.conn = db.conn
        
    def total_records(self, table):
        """Return the total number of records in a given table
        
        Keyword arguments:
        table -- the table to get the number of records from
        Return: the total number of records
        """
        # Execute total records
        self.cursor.execute(queries.TOTAL_RECORDS.format(table))
        # Return count
        return self.cursor.fetchone()['COUNT(*)']

    def get_records(self, table, current_page = 0):
        """Return records by given table name and given current_page 
            if paginated (current_page > 0) otherwise return all records
        
        Keyword arguments:
        table -- table name to get records from
        current_page -- the index to be current_page
        Return: list of records
        """
        # Limit 10 records per page
        records_per_page = current_page * 10
        
        # SELECT records from table
        query = queries.GET_RECORDS.format(table)
        
        # Pageinate if the current page is at least 0. Otherwise return all records.
        if current_page > -1:
            # Add offset
            query += queries.OFFSET_RECORD.format(records_per_page)
        
        # Execute query
        self.cursor.execute(query)
        
        # Return records
        return self.cursor.fetchall()
    
    def get_order_item_inv_id(self, inventory_id):
        """Return order items with given inventory_id
        
        Keyword arguments:
        inventory_id -- inventory_id to filter for
        Return: order items with given inventory_id
        """
        self.cursor.execute(queries.GET_ORDER_ITEM_INV_ID.format(inventory_id))
        return self.cursor.fetchall()
    
    def get_record(self, table, record_id):
        """Return records by given table name and given current_page if paginated
        
        Keyword arguments:
        table -- table name to get records from
        current_page -- the index to be current_page
        Return: list of records
        """
        # Execute get record
        self.cursor.execute(queries.GET_RECORD.format(table,table, record_id))
        # Return record
        return self.cursor.fetchone()
    
    def create_record(self, table, data):
        """Insert record in given table
        
        Keyword arguments:
        table -- table in database to insert record in
        data -- data to create new record with
        """
        # Placeholders
        placeholders = ', '.join(['%s'] * len(data))
        # Columns
        columns = ', '.join(data.keys())
        # Values
        values = list(data.values())
        # Execute create record
        self.cursor.execute(queries.CREATE_RECORD.format(table, columns, placeholders), values)
        # Commit change
        self.conn.commit()
        # Get id that was created
        last_insert_id = self.cursor.lastrowid
        # Return record after created
        return self.get_record(table, last_insert_id)
    
    def delete_record(self, table, record_id):
        """Delete record by record_id
        
        Keyword arguments:
        table -- table of record to be deleted
        record_id -- id of item to be deleted
        """
        # Execute delete record
        self.cursor.execute(queries.DELETE_RECORD.format(table, table, record_id))
        # Commit change
        self.conn.commit()
        
    def update_record(self, table, record_id, record):
        """Update record by given table, record_id and record
        
        Keyword arguments:
        table -- table of record to be updated
        record_id -- id of item to be updated
        record -- new record to replace old record with
        """
        # Data to be updated
        set_q = ", ".join([f"{key} = %s" for key in record.keys()])
        # Record data
        record = list(record.values()) 
        # Execute update record
        self.cursor.execute(queries.UPDATE_RECORD.format(table, set_q, table, record_id), record)
        # Commit change
        self.conn.commit()
        
    def get_columns(self, table):
        """Return list of columns
        
        Keyword arguments:
        table -- table to get columns from
        Return: Return list of columns
        """
        # Execute get columns
        self.cursor.execute(queries.GET_COLUMNS.format(constants.DB_NAME, table))
        # Get all columns
        columns = self.cursor.fetchall()
        # Return column fields
        return [column['Field'] for column in columns]  
      
    def record_exists(self, table, record_id):
        """Return if record exists
        
        Keyword arguments:
        table -- table of record to be checked
        record_id -- record id to check if it exists
        Return: if record exists
        """
        # Execute record exists
        self.cursor.execute(queries.RECORD_EXISTS.format(table, table, record_id))
        # Return result
        return self.cursor.fetchone()['result']
    
    def sum_records(self, table, field):
        """Sum of a certain given field within a given table
        
        Keyword arguments:
        table -- table that field is in
        field -- field to calculate sum of
        Return: sum of a certain given field
        """
        # Execute sum records
        self.cursor.execute(queries.SUM_RECORDS.format(field, table))
        # Return total
        return self.cursor.fetchone()['total']
    
    def sum_by_product(self, table, field):
        """Return sum by product
        
        Keyword arguments:
        table -- table that field is in
        field -- field to calculate sum of
        Return: sum by product
        """
        # Execute sum by product
        self.cursor.execute(queries.SUM_BY_PRODUCT.format(field, table))
        # Return sum by product
        return self.cursor.fetchall()
    
    def sales_by_date(self):
        """Returns distict orders grouped by date and the price summed.
        
        Return: distict orders grouped by date and the price summed.
        """
        # Get distict orders grouped by date and the price summed.
        self.cursor.execute(queries.SALES_BY_DATE)
        
        # Return result
        return self.cursor.fetchall()
