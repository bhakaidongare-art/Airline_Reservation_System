
import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Bhakti@2711",
    database="airline_reservation"
)

cursor = con.cursor()

print("\n===== ADMIN DASHBOARD =====")

cursor.execute("SELECT COUNT(*) FROM passengers")
total_passengers = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM flights")
total_flights = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM bookings")
total_bookings = cursor.fetchone()[0]

print("Total Passengers:", total_passengers)
print("Total Flights:", total_flights)
print("Total Bookings:", total_bookings)

cursor.close()
con.close()
