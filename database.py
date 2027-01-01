
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

con = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

cursor = con.cursor()

print("MySQL Connected Successfully!")

cursor.execute("SELECT * FROM flights")

print("\nAvailable Flight Details:")

flights = cursor.fetchall()

for flight in flights:
    print(flight)

cursor.close()
con.close()
