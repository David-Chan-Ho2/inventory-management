from db.db import DBManager
from controllers.controller import Controller

def main():
    """Starting point of the program"""
    try:
        # Initiate Database
        db = DBManager()

        # Tables in database
        tables = db.get_tables()

        # Data Analysis
        controller = Controller(db)

        # Main Menu
        controller.main_menu(tables)
    except Exception as e:
        # Print Error
        print("Error: ", e)
    finally:
        # Drop database
        db.drop_db()
        # Close database
        db.close_db()

if __name__ == "__main__":
    main()
