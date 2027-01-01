
import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Bhakti@2711",
    database="airline_reservation"
)

cursor = con.cursor()

query = """
SELECT 
    passengers.name,
    flights.flight_no,
    flights.source,
    flights.destination,
    bookings.booking_date
FROM bookings
JOIN passengers
ON bookings.passenger_id = passengers.passenger_id
JOIN flights
ON bookings.flight_id = flights.flight_id
"""

cursor.execute(query)

records = cursor.fetchall()

print("\n===== BOOKING DETAILS =====")

for row in records:
    print("Passenger Name:", row[0])
    print("Flight Number:", row[1])
    print("From:", row[2])
    print("To:", row[3])
    print("Booking Date:", row[4])
    print("---------------------------")

cursor.close()
con.close()
