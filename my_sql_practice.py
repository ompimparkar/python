import mysql.connector
from mysql.connector import Error

connection = None

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="om@8591513538",
        database="employeedb"
    )

    print("Database Connected Successfully!")

    cursor = connection.cursor()

    cursor.execute("SHOW TABLES")

    for table in cursor.fetchall():
        print(table)

    cursor.close()

except Error as e:
    print("Error:", e)

finally:
    if connection and connection.is_connected():
        connection.close()
        print("Connection Closed")