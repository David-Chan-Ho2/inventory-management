import csv
import random
import datetime
import utils.constants as constants
import db.queries as queries

 # Stores unique product codes
product_codes = set()
# Stores unique customer emails
customer_emails = set()
# Stores inventory records
inventory_records = []
# Stores customers records
customer_records = []
# Stores orders records
orders_records = []
# Stores order_items records
order_items_records = []

# Seed random
random.seed(100)

def extract_data(file):
    """Extract data from csv file
    
    Keyword arguments:
    file -- csv file to be extrat data from
    """
    # Open csv file
    with open(file, encoding="Latin-1") as f:
        # Instantiate csv reader
        csv_file = csv.reader(f)

        # Skip headers
        next(f)

        # loop each line throughout the csv file
        for lines in csv_file:
            # Product code
            product_code = lines[12]
            # Customer name combine first and last name
            first_name = lines[-2]
            last_name = lines[-3]
            customer_name = ' '.join([first_name, last_name])
            # Customer email
            customer_email = ''.join([first_name[0].lower(), last_name.lower(), "@email.com"])

            # Country
            country = lines[-5]

            # Skip countries that are not in the USA
            if (country != 'USA'):
                continue
           
            # Create new inventory if product_code is unique
            if product_code not in product_codes:
                # Convert Price to float to be used in unit_price and cost
                price = float(lines[2])
           
                # Add inventory record
                inventory_records.append({
                    "product_code": product_code,
                    "quantity_available": random.randint(40, 200),
                    "unit_price": price,
                    "cost": f"{(.7 * price):.2f}",
                    "supplier_name": lines[13]
                })
                
                # Add product_code to product_codes set
                product_codes.add(product_code)

            # Create new customer if customer_email is unique
            if customer_email not in customer_emails:
                
                # Add customer record
                customer_records.append({
                    "customer_name": customer_name,
                    "email": customer_email,
                    "phone": lines[14],
                    "address_1": lines[15],
                    "address_2": lines[16],
                    "city": lines[17],
                    "state": lines[18],
                    "postal_code": lines[19]
                })

                # Add customer_email to customer_emails set
                customer_emails.add(customer_email)

            # Date ordered
            date_ordered = datetime.datetime.strptime(lines[5], "%m/%d/%Y %H:%M").replace(year=2023)
            
            # Create orders
            orders_records.append({
                "customer_email": customer_email,
                "status": lines[6],
                "date_ordered": date_ordered
            })

def get_id(records, lookup):
    """Get id
    
    Keyword arguments:
    records -- which records to get
    lookup -- which field to look for
    Return: id
    """
    return list(records).index(lookup) + 1

def assign_id_orders():
    """Assign id to orders
        Replace customer name with id.
        This is done to avoid database search to find each id
        Find index in customer_emails.
        Add 1 to get customer id
    Keyword arguments:
    argument -- description
    Return: return_description
    """
    for order in orders_records:
        # Get id from index + 1
        customer_id = get_id(customer_emails, order['customer_email'])
        # Assign customer id to orders
        order['customer_id'] = customer_id
        # Delete Order's 'customer_email'
        del order['customer_email']

def generate_products():
    """Generate products"""
    for order in orders_records:
        # Orders id
        orders_id = get_id(orders_records, order)
        # Products
        products = []
        # Total quantity
        total_quantity = 0
        # Total price
        total_price = 0

        # Add 1-5 products to each orders
        for _ in range(random.randint(1,5)):
            # Get random index from inventory
            product_index = random.randint(0,len(inventory_records) - 1)
            # Get inventory with index
            inventory = list(inventory_records)[product_index]
            # Randomly assign quantity
            quantity = random.randint(1,9)
            # Get subtotal from quantity
            subtotal = round(inventory['unit_price'] * quantity, 2)
            # Get id from list index + 1
            inventory_id = get_id(product_codes, inventory['product_code'])
            # Add quantity
            total_quantity += quantity
            # Add subtotal
            total_price += subtotal
            
            order_items_records.append({
                'orders_id': orders_id,
                'inventory_id': inventory_id,
                'subtotal': subtotal,
                'quantity': quantity
            })
            
            order_item_id = len(order_items_records)
            # Assign products to tuple of quantity, subtotal
            products.append(str(order_item_id))
        
        # Assign price to order
        order['price'] = total_price
        # Assign quantity to order
        order['quantity'] = total_quantity
        # Assign products to order
        # Array cannot be used with SQL. So it much be converted into a string.
        order['products'] = ','.join(products)
        
def bulk_create(cursor):
    """Bulk create seed data with given db cursor
    
    Keyword arguments:
    cursor -- db cursor to execute sql functions
    """
    
    # Prepare data for bulk creation
    data = [
        ("inventory", inventory_records),
        ("customer", customer_records),
        ("orders", orders_records),
        ("orderitem", order_items_records)
    ]

    # Bulk create records
    for table, records in data:
        placeholders = ', '.join(['%s'] * len(records[0]))
        columns = ', '.join(records[0].keys())
        query = queries.CREATE_RECORD.format(table, columns, placeholders)
        values = [tuple(record.values()) for record in records]
        cursor.executemany(query, values)

def seed_db(cursor):
    """Seed data into database
    
    Keyword arguments:
    cursor -- cursor of database
    """
    # Extract data from csv file
    extract_data(constants.SEED_FILE)
    
    # Assign Id to orders
    assign_id_orders()
   
    # Generate products in orders
    generate_products()
        
    # Bulk create
    bulk_create(cursor)