from views.view import View
from models.model import Model
import math
from utils.helpers import format_price, sort_dict
import datetime
import pandas as pd

class Controller():
    """Controller manages view and model."""
    
    def __init__(self, db):
        self.view = View()
        self.model = Model(db)
    
    def main_menu(self, tables):
        """Main menu
        
        Keyword arguments:
        tables -- description
        """
        while True:
            # Displays main menu
            print("Main Menu")
            
            # options
            options = tables + ['Analysis', 'Exit']
            
            # Print options
            self.print_options(options)
            
            # Command prompt
            cmd = input("> ")
            
            # Exit program
            if cmd == str(len(options)):
                break
            
            # Analysis menu
            if cmd == str(len(options) - 1):
                self.analysis_menu()
            # Records menu
            elif cmd in [str(i + 1) for i in range(len(tables))]:
                self.records_menu(tables, int(cmd))
            # Invaild option
            else:
                print("Pick a valid option")
    
    def record_exists(self, table, record_id):
        """Return if record exists
        
        Keyword arguments:
        table -- table of record to be checked
        record_id -- record id to check if it exists
        Return: if record exists
        """
        # Check if record exists
        return self.model.record_exists(table, record_id)
    
    def print_options(self, table):
        """Print options
        
        Keyword arguments:
        table -- table options to be printed
        """
        # Print options
        self.view.print_options(table)
        
    def print_records(self, table, current_page):
        """Print records
        
        Keyword arguments:
        table -- print records of table
        current_page -- the page to be printed
        """
        # Get records 
        records = self.model.get_records(table, current_page)
        # Get total records
        total_records = self.model.total_records(table)
        # Get total pages
        total_pages = math.ceil(total_records / 10)
        # Print records
        self.view.print_records(table, records)
        # Return total pages
        return total_pages
    
    def print_record(self, table, record_id):
        """Print record by given table and record_id
        
        Keyword arguments:
        table -- record in table to be printed
        record_id -- record_id of record to be printed
        """
        # Get record
        record = self.model.get_record(table, record_id)
        # Print record
        self.view.print_record(record)
        
    def delete_record(self, table, record_id):
        """Delete record by given record_id and table
        
        Keyword arguments:
        table -- record of table to be deleted
        record_id -- id of record to be deleted
        """
        # Delete record
        self.model.delete_record(table, record_id)
        
    def update_record(self, table, record_id):
        """Update record by given record_id and table
        
        Keyword arguments:
        table -- record of table to be updated
        record_id -- id of record to be updated
        """
        # Get record
        record = self.model.get_record(table, record_id)
        # Get new record data
        data = self.view.update_record(record)     
        # Update record   
        self.model.update_record(table, record_id, data)
        
    def create_orders(self, new_record):
        """Create new orders"""
        # Get customer id
        while True:
            # User input customer id
            customer_id = int(input("Customer id: "))
            
            # Check if customer exists
            if not self.record_exists("customer", customer_id):
                print("Customer not found")
            else:
                break
        
        # Cart menu
        cart = self.cart_menu()
        # Calculate products
        order = self.calculate_products(cart)
        
        # Get products
        products = order['products']
        
        # Lower inventory quantity available
        for inventory_id, value in products.items():
            # Get quantity bought
            quantity = value[0]
            # Get inventory
            inventory = self.model.get_record("inventory", inventory_id)
            # Get the quantity_available
            quantity_available = inventory['quantity_available']
            # Create update inventory data
            update_inventory = {**inventory, "quantity_available": quantity_available - quantity}
            # Update inventory quantity_available
            self.model.update_record("inventory",  inventory_id, update_inventory)
        
        # New order
        new_record = {
            **order,
            "products": ','.join(list(products.keys())),
            "customer_id": customer_id, 
            "status": "Not Shipped Yet",
            'date_ordered': datetime.date.today(),
        }
        
        # Create and get orders
        orders = self.create_record("orders", new_record)
        # Get orders_id
        orders_id = orders['orders_id']
        
        # Create orderitems
        for inventory_id, product in products.items():
            new_order_item = {
                'orders_id': orders_id,
                'inventory_id': inventory_id,
                'subtotal': product[1],
                'quantity': product[0]
            }
            self.create_record("orderitem", new_order_item)
        
    def create_record(self, table, new_record):
        """Create record by given table
        
        Keyword arguments:
        table -- record to be created in
        new_record -- optional record with default values
        """
        # Get columns of table except id
        columns = self.model.get_columns(table)[1:]
        # User asked for record data
        record = self.view.create_record(columns, {**new_record})
        # Create record
        return self.model.create_record(table, record)

    def record_menu(self, current_table):
        """Displays record menu and prompts user record options
        
        Keyword arguments:
        current_table -- the table that the record exists in
        """
        # Prompt user for record id
        record_id = int(input("record id: "))
        
        # Checks if exists
        exists = self.record_exists(current_table, record_id)
        
        # Record menu error
        record_error = ""
        
        # Options
        options = ["Delete", "Update", "Back"]
        
        # Remove delete and update from orderitem options
        if current_table == "orderitem":
            options.remove("Delete")
            options.remove("Update")
        
        # Add Analysis to inventory options
        if current_table == "inventory":
            options.insert(2, "Analysis")
        
        while True:
            
            if not exists:
                print("Inventory does not exists")
                input("press any button to continue")
                break
            
            # Prints record data
            self.print_record(current_table, record_id)

            # Displays error
            print(record_error)
            
            
            # Prints record options
            self.view.print_options(options, True)
            
            # Prompt user menu cmd
            cmd = input("> ")
            
            # Resets error
            record_error = ""

            # Go back to records menu
            if cmd == str(len(options)):
                break
            
            if cmd == "1":
                # Delete record
                self.delete_record(current_table, record_id)
                break
            elif cmd == "2":
                # Update record
                self.update_record(current_table, record_id)
                break
            elif cmd == "3" and current_table == "inventory":
                self.inventory_over_time(record_id)
            else:
                # Prompts user of invalid option
                record_error = "Invalid option"

    def sum_records(self, table, field):
        """Sum of a given field in a given table
        
        Keyword arguments:
        table -- table to get sum of
        field -- field of table to sum 
        """
        # Result of sum records
        result = self.model.sum_records(table, field)
        # View sum records
        self.view.sum_records(result)
        # return result
        return result
    
    def sum_by_product(self, table, field):
        """Sum by product"""
        # Get result of sum by product
        result = self.model.sum_by_product(table, field)
        # View sum by product
        self.view.sum_by_product(result)

    def inventory_over_time(self, inventory_id):
        """Get inventory over time report
        
        Keyword arguments:
        inventory_id -- get inventory over time
        Return: inventory over time report
        """
        # Print Inventory over time
        print("Inventory over time")
        # Get order item
        orderitems = self.model.get_order_item_inv_id(inventory_id)
        # Get inventory
        inventory = self.model.get_record("inventory", inventory_id)
        # Quantity currently
        quantity_available = inventory["quantity_available"]
        # Quantity before any were being sold
        quantity_beginning = quantity_available
        # Date to quantity dictionary
        date_quantity = {}
        
        for item in orderitems:
            orders_id = item['orders_id']
            quantity = item['quantity']
            order = self.model.get_record("orders", orders_id)
            date_ordered = order['date_ordered']
            
            # Add quantity to quantity_beginning
            quantity_beginning += quantity
            
            if date_ordered not in date_quantity:
                    # If date_ordered doesnt exist create new key and value
                date_quantity[date_ordered] = quantity
            else:
                # If date_ordered exist add quantity
                date_quantity[date_ordered] += quantity
                
        print("Quantity in beggining", quantity_beginning) 
        print("Quantity available now", quantity_available)
        
        # Inventory over time dict
        inv_over_time = {}
        # Create quantity counter
        quantity_counter = quantity_beginning
        # Sort date quantity
        sorted_date_quantity = sort_dict(date_quantity)
        
        for date, quantity in sorted_date_quantity.items():
            # Assign counter - quantity to date
            inv_over_time[date] = quantity_counter - quantity
            # Subtract from quantity counter
            quantity_counter -= quantity

        # View inventory over time
        self.view.inventory_over_time(inv_over_time)
                
    def create_sales_report(self, orders):
        """Create sales report in analysis menu
            Keyword arguments:
            orders -- orders to create report from
            Return: sales report
        """
        # Report
        report = {}

        for order in orders:
            # Get products
            orderitem_ids = order['products'].split(',')
            
            for orderitem_id in orderitem_ids:
                orderitem = self.model.get_record("orderitem", orderitem_id)
                inventory_id = orderitem['inventory_id']
                inventory = self.model.get_record("inventory", inventory_id)
                
                # Get quantity
                quantity = orderitem['quantity']
                # Get subtotal
                subtotal = orderitem['subtotal']
                # Get cost
                subcost = quantity * inventory['cost']
                # Get revnue
                subrevenue = subtotal - subcost
                
                if not inventory_id in report:
                    # If it is not in report assign new key and values
                    report[inventory_id] = [subtotal, subcost, subrevenue]
                else:
                    # Add subtotal
                    report[inventory_id][0] += subtotal
                    # Add subcost
                    report[inventory_id][1] += subcost
                    # Add revenue
                    report[inventory_id][2] += subrevenue

        # Return report
        return report
    
    def sales_report(self):
        """Sales report"""
        # Get orders for Sales Report
        orders = self.model.get_records("orders", -1)

        # Create sales report
        report = self.create_sales_report(orders)
        
        # Columns for sales report df
        columns = ["Total", "Cost", "Revenue"]
    
        # Create sales report df
        df = pd.DataFrame(report.values(), columns=columns, index=report.keys()).sort_index()
        
        # Print df
        print(df)
    
        # Total Sales
        total_sales = sum(df["Total"])
        print("\nTotal sales: ", format_price(total_sales))
    
        # Total Cost
        total_costs = sum(df["Cost"])
        print("\nTotal costs: ", format_price(total_costs))
        
        # Total Revenue
        revenue = total_sales - total_costs
        print('\nTotal revenue', format_price(revenue))
    
    def sales_by_date(self):
        """Sales by date"""
        # Orders date and sum sales
        date_sales = self.model.sales_by_date()
        
        # Print sales by date
        self.view.print_sales_by_date(date_sales)
      
    def analysis_menu(self):
        """Displays user of data analytics"""
        
        while True:
            # Print Title
            print("Analysis Menu")
            
            # Options
            options = ['Total Inventory', 'Sales Report', 'Sales By Date', 'Back']
            
            # Print Options
            self.view.print_options(options)
            
            # User Input
            cmd = input("> ")
            
            # Go to main menu
            if cmd == str(len(options)):
                break
            
            if cmd == '1':
                # Total inventory still available for sale
                print("Total Inventory: ", end=" ")
                self.sum_records("inventory", "quantity_available")
            elif cmd == '2':
                # Sales report
                self.sales_report()
            elif cmd == '3':
                # Sales by date
                self.sales_by_date()
    
    def cart_menu(self):
        """Cart menu that allows user to purchase items
            Return: cart
        """
        # Cart
        cart = {}
        # Cart error
        cart_error = ""
         
        while True:
            # Display options
            options = ["Add to cart", "Remove from cart", "Clear cart", "Back"]
            
            # Displays cart options
            self.view.print_options(options, True)

            # Print error
            print(cart_error)
            
            # User input
            cmd = input("> ")
            
            # Reset error
            cart_error = ""
            
            if cmd == '4':
                break
            
            if cmd == '1':
                # Get inventory id
                inventory_id = int(input("Inventory id: "))
                
                # Check if inventory with id exists in record
                exists = self.record_exists("inventory", inventory_id)
                
                if not exists:
                    cart_error = "Inventory does not exist"
                    continue
                    
                # Get quantity amount
                quantity = int(input("Quantity: "))
                
                # Get inventory from database
                inventory = self.model.get_record("inventory", inventory_id)
                
                # Get quantity available from inventory
                quantity_available = inventory['quantity_available']
                
                # Check if quantity input is less than quantity_available
                if quantity < quantity_available:
                    # Set cart inventory
                    cart[str(inventory_id)] = quantity
                    print("Product add to cart")
                else:
                    print("Invalid amount")
            elif cmd == '2':
                # Remove item from cart
                inventory_id = int(input("Inventory id: "))
                del cart[str(inventory_id)]
            elif cmd == '3':
                # Clear cart
                cart = {}
        
        # Return cart
        return cart
  
    def calculate_products(self, cart):
        """Purchase menu. Get product id, total quantity and price from cart.
        
        Keyword arguments:
        cart -- to get products
        Return: part of orders data
        """
        # Products
        products = {}
        # Total price
        total_price = 0
        # Total quantity
        total_quantity = sum(cart.values())
        
        for inventory_id, quantity in cart.items():
            # Get inventory
            inventory = self.model.get_record("inventory", inventory_id)
            # Get subtotal
            subtotal = inventory['unit_price'] * quantity
            # Get total price
            total_price += subtotal
            # Assign quantity and subtotal to products
            products[str(inventory_id)] = (quantity, subtotal)
        
        # Return products, quantity and price
        return {
            "products": products,
            "quantity": total_quantity,
            "price": total_price
        }
    
    def records_menu(self, tables, cmd):
        """Records menu 
        
        Keyword arguments:
        tables -- list of tables
        cmd -- command
        """
        # Current page
        current_page = 0
        # Records error
        records_error = ""
        # Current table
        current_table = tables[cmd - 1]
        # Options
        options = ['Next', 'Previous', 'Go to page', 'Create', 'Select', 'Back']
            
        if current_table == "orderitem":
            options.remove('Create')
        
        while True:
            # Print records and get total pages
            total_pages = self.print_records(current_table, current_page)
             
            # Print options
            self.view.print_options(options, True)
            
            # Print current page number / total pages
            print(f"{current_page + 1:>45}/{total_pages}")
            
            # Print error
            print(records_error)
            
            # User input
            cmd = input("> ")
            
            # Resets error
            records_error = ""
            
            # Back program
            if cmd == str(len(options)):
                break
            
            if cmd == "1" and current_page < total_pages - 1:
                # Next page
                current_page += 1
            elif cmd == "2" and current_page > 0:
                # Previous page
                current_page -= 1
            elif cmd == "3":
                # Go to specific page
                current_page, records_error = self.gotopage_menu(total_pages)
            elif cmd == "4" and current_table != "orderitem":
                new_record = {}
                
                if current_table == "orders":
                    self.create_orders(new_record)
                else:
                    self.create_record(current_table, new_record)
            elif cmd == str(len(options) - 1):
                # Select a record
                self.record_menu(current_table)
            else:
                # Set error
                records_error = "Invalid option"
    
    def gotopage_menu(self, total_pages):
        """Go to page menu
        
        Keyword arguments:
        total_pages -- number of total pages
        Return: current_page and error
        """
        # Assign current page
        current_page = 0
        # Initiate erro
        error = ""
        # User input to go to new page
        gotopage = int(input("Page: ")) - 1
        # Only goes to pages that are its in the page boundaries
        if gotopage < total_pages:
            current_page = gotopage
        else:
            # error
            error = "Invalid page number"
        # return current_page and error
        return current_page, error