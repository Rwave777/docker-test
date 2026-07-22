import time
import mysql.connector

# DB起動を待つ（簡易的な待機）
print("DB起動を待っています...")
time.sleep(10)

connection = mysql.connector.connect(
    host="db",
    port=3306,
    user="root",
    password="secret",
    database="testdb"
)

cursor = connection.cursor()
cursor.execute("SELECT VERSION()")
result = cursor.fetchone()
print(f"MySQLバージョン: {result[0]}")

connection.close()