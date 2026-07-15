"""
Database module.

Handles database connection and operations.
"""

import sqlite3


DATABASE_NAME = "inventory.db"



def get_connection():
    """
    Creates and returns SQLite database connection.
    """

    return sqlite3.connect(DATABASE_NAME)