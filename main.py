from backend.connection import getConnection
import mysql.connector

def main():
    db_connection = None
    try:
        db_connection = getConnection()
        if db_connection.is_connected():
            print("Successfully connected")

        else:
            print("Failed to established a database connection.")

    except Exception as e:
        print(f"Error occurred: {e}")

    finally:
        if db_connection and db_connection.is_connected():
            db_connection.close()
            print("Database connection closed.")

if __name__ == "__main__":
    main()