
import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Bhakti@2711",
    database="airline_reservation"
)

cur = con.cursor()

print("\n===== CANCEL TICKET =====")

booking_id = int(input("Enter Booking ID: "))

cur.execute(
    "SELECT * FROM bookings WHERE booking_id = %s",
    (booking_id,)
)

result = cur.fetchone()

if result:
    cur.execute(
        "DELETE FROM bookings WHERE booking_id = %s",
        (booking_id,)
    )

    con.commit()
    print("Ticket Cancelled Successfully!")

else:
    print("Booking ID Not Found!")

cur.close()
con.close()
