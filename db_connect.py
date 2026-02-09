from db_config import get_connection

connection = get_connection()
cur = connection.cursor()

#Creating Database
cur.execute("CREATE DATABASE IF NOT EXISTS student_db")
print("Database Created")
connection.close()

