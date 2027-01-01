

import mysql.connector
from datetime import date

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Bhakti@2711",
    database="airline_reservation"
)

cursor = con.cursor()

print("===== FLIGHT BOOKING =====")

passenger_id = int(input("Enter Passenger ID: "))
flight_id = int(input("Enter Flight ID: "))

query = """
INSERT INTO bookings (passenger_id, flight_id, booking_date)
VALUES (%s, %s, %s)
"""

cursor.execute(query, (passenger_id, flight_id, date.today()))
con.commit()

booking_id = cursor.lastrowid

cursor.execute("""
SELECT passengers.name, flights.flight_no,
flights.source, flights.destination, bookings.booking_date
FROM bookings
JOIN passengers ON bookings.passenger_id = passengers.passenger_id
JOIN flights ON bookings.flight_id = flights.flight_id
WHERE bookings.booking_id = %s
""", (booking_id,))

ticket = cursor.fetchone()

print("\n===== TICKET RECEIPT =====")
print("Booking ID:", booking_id)
print("Passenger Name:", ticket[0])
print("Flight Number:", ticket[1])
print("From:", ticket[2])
print("To:", ticket[3])
print("Booking Date:", ticket[4])
print("---------------------------")
print("Ticket Booked Successfully!")

cursor.close()
con.close()
