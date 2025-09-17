import pandas as pd
from utils.helpers import format_price, sort_dict
import datetime
import matplotlib.pyplot as plt

class View():
    """View manages menu and display data into the console output"""
    
    def print_options(self, options, horizontal = False):
        """Print given options
        
        Keyword arguments:
        options -- options to be printed
        horizontal -- if the options should be printed horizontally
        """
        # Loop each option
        for idx, option in enumerate(options):
            # Titel option
            title = option.title()
            # Number option
            num = idx + 1
            # If horizontal then print horizontally. A(1) B(2) C(3)
            if horizontal:
                print(f"{title}({num})", end=" ")
            else:
                # Print Vertically  A(1) \n B(2) \n C(3)
                print(f"{num}) {title}")

        # New line after all horizontal options are printed
        if horizontal:
            print()
       
    def create_record(self, columns, data):
        """Create new record menu by given columns
        
        Keyword arguments:
        columns -- columns to be inserted
        Return: new record to be inserted
        """
        # Create record and insert default data ie. date_ordered as today
        record = {**data}
        
        for column in columns:
            # Only add data that doesnt have default data
            if column not in record.keys():
                # User input for record column
                value = input(f"{column}: ")
                # Assign record column with value
                record[column] = value
          
        # Return record  
        return record
    
    def update_record(self, record):
        """Update record menu by given record.
        
        Keyword arguments:
        record -- record to be updated
        Return: record to be updated
        """
        for k, v in record.items():
            # If record is updated update date_ordered
            if 'date' in k:
                record['date_ordered'] = datetime.date.today()
                continue
            
            # Cannot change primary key or foreign key id
            if '_id' not in k:
                # User input of column followed by old value
                value = input(f"{k} ({v}): ")
                
                # If the user input is blank then it will reassign the old value
                if value == "":
                    value = v
                
                # Assign value
                record[k] = value
        
        # Return record
        return record
    
    def print_records(self, table, records):
        """Tabulates given records and table
        
        Keyword arguments:
        table -- table of records to be displayed
        records -- records to be displayed
        """
        # Tabluate into dataframe
        df = pd.DataFrame(records)
        # set index as [table]_id instead of pandas index
        df = df.set_index(f'{table}_id')
        # Print Table name
        print(table.capitalize())
        # Print dataframe
        print(df)
        
    def print_record(self, record):
        """Print record record as a Series
        
            Keyword arguments:
            record -- record to be displayed
        """
        # Tabluate into series
        ser = pd.Series(record)
        # Print Record
        print(ser)

    def print_sales_by_date(self, date_sales):
        """Print sales by date with given date sales
        
        Keyword arguments:
        date_sales -- date and sales dict to be printed
        Return: sales by date
        """
        # Create df
        df = pd.DataFrame(date_sales)
        
        # Print df
        print(df)
        
        # Chart data
        chart = [df['date_ordered'], df['total'], "Sales by Date", "Date", "Sales"]
        
        # Show Chart
        self.show_chart(chart)
        
    def sum_records(self, result):
        """Display the sum of record's given result
        
        Keyword arguments:
        result -- result of field to be summed
        """
        # Print sum of records
        print(format_price(result))
    
    def inventory_over_time(self, inv_over_time):
        """Display inventory over time and its chart
        
        Keyword arguments:
        inv_over_time -- inventory over time data
        """
        # Sort inv over time dict
        sorted_inv_over_time = sort_dict(inv_over_time)
        
        # Create dataframe
        dfi = pd.DataFrame(sorted_inv_over_time.values(), columns=['quantity'], index=sorted_inv_over_time.keys())
        
        # print dataframe
        print(dfi)
        
        # Chart data
        chart = [dfi.index, dfi['quantity'], "Inventory over time", "Date", "Quantity"]
        
        # Show chart
        self.show_chart(chart)
        
    def sum_by_product(self, data):
        """Product Sum
        
        Keyword arguments:
        data -- data to be displayed
        """
        # Print Title
        print("Sum by Product")
        # Tabulate into dataframe
        df = pd.DataFrame(data)
        # Set index to inventory id
        df = df.set_index("inventory_id")
        # Format total into price 
        df["total"] = df["total"].map(format_price)
        # Print dataframe
        print(df)
        
    def generate_chart(self, chart):
        """Generate chart with given chart data
        
        Keyword arguments:
        chart -- chart data to be generate chart
        """
        # Deconstruct chart data
        x, y, title, xlabel, ylabel = chart
        
        # Show Chart
        plt.plot(x, y)
        plt.title(title)
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.show()
    
    def show_chart(self, chart):
        """Shows chart with given x, y, title, xlabel, ylabel
        
        Keyword arguments:
        chart -- chart
        y -- y of chart
        title -- title of chart
        xlabel -- x label of chart
        ylabel -- y label of chart
        """
        # Options
        options = ['Show Chart', 'Back']

        while True:
            # Show options
            self.print_options(options)

            # User input
            cmd = input("> ")

            # Chart
            if cmd == '1':
                # Generate chart
                self.generate_chart(chart)
            elif cmd == '2':
                # Back
                break
