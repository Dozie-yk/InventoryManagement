"""
Database module.

Handles SQLite database connection,
table creation, inserting data,
and retrieving inventory records.
"""

import sqlite3


DATABASE_NAME = "inventory.db"


def get_connection():
    """
    Creates a connection to SQLite database.
    """

    return sqlite3.connect(DATABASE_NAME)



def create_table():
    """
    Creates inventory table if it does not exist.
    """

    connection = get_connection()

    cursor = connection.cursor()


    cursor.execute("""
        CREATE TABLE IF NOT EXISTS inventory (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            item_name TEXT NOT NULL,

            quantity INTEGER NOT NULL,

            price REAL NOT NULL

        )
    """)


    connection.commit()

    connection.close()



def insert_inventory(items):
    """
    Inserts inventory items into SQLite database.
    Prevents duplicate records.
    """

    connection = get_connection()

    cursor = connection.cursor()


    cursor.execute(
        "SELECT COUNT(*) FROM inventory"
    )

    count = cursor.fetchone()[0]


    if count == 0:

        cursor.executemany(
            """
            INSERT INTO inventory
            (item_name, quantity, price)

            VALUES (?, ?, ?)
            """,

            items
        )


    connection.commit()

    connection.close()



def get_inventory():
    """
    Reads inventory records from database.
    """

    connection = get_connection()

    cursor = connection.cursor()


    cursor.execute(
        "SELECT item_name, quantity, price FROM inventory"
    )


    data = cursor.fetchall()


    connection.close()


    return data