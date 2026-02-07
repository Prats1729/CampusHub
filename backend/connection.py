import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG

def getConnection():
    """
   Establishes a connection to the MySQL database using credentials from config.py.

   This function attempts to connect to the database specified in the DB_CONFIG
   dictionary found in the config module. It prints a success message upon
   successful connection and handles connection errors by raising an exception.

   Returns:
       mysql.connector.connection.MySQLConnection: An active database connection object.

   Raises:
       Exception: If the database connection fails for any reason (e.g., incorrect
                  credentials, database not running, network issues).
   """

    try:
        connection = mysql.connector.connect(
            host=DB_CONFIG["host"],
            user=DB_CONFIG["user"],
            password=DB_CONFIG["password"],
            database=DB_CONFIG["database"]
        )

        print("Connection succesfull!")
        return connection



    except Error as e:
        raise Exception(f"Database connection failed: {e}")
