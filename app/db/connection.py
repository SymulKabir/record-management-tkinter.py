import mysql.connector
from app.db.migrate import init_table

HOST = "127.0.0.1"
USER = "nextuser"
PASSWORD = "StrongPassword123!"
DB_NAME = "student"
TABLE_NAME = "contacts"

# Connect to MySQL server (without selecting a database)
db_instance = mysql.connector.connect(
    host=HOST,
    user=USER,
    password=PASSWORD
)

db = db_instance.cursor()

# Create the database if it doesn't exist
db.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")

# Close the first connection
db.close()
db_instance.close()

# Reconnect with the database selected
db_instance = mysql.connector.connect(
    host=HOST,
    user=USER,
    password=PASSWORD,
    database=DB_NAME
)

db = db_instance.cursor()


init_table(db_instance, db, TABLE_NAME)
 
