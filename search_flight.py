
import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Bhakti@2711",
    database="airline_reservation"
)

cursor = con.cursor()

print("===== AIRLINE RESERVATION SYSTEM =====")

source = input("Enter Source City: ")
destination = input("Enter Destination City: ")

query = """
SELECT * FROM flights
WHERE source = %s AND destination = %s
"""

cursor.execute(query, (source, destination))

flights = cursor.fetchall()

if flights:
    print("\nAvailable Flights:")
    for flight in flights:
        print(flight)
else:
    print("No Flights Available!")

cursor.close()
con.close()
