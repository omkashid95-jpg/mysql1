
import mysql.connector
try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="876706"
    )

    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS cric_player")
    print("Database created successfully ✅")

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="876706",
        database="cric_player"
    )
    print("Connected to cric_player ✅")

except Exception as e:
    print("Error:", e)
