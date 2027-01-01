
import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Bhakti@2711",
    database="airline_reservation"
)

cursor = con.cursor()

print("===== PASSENGER REGISTRATION =====")

name = input("Enter Passenger Name: ")
age = int(input("Enter Age: "))
gender = input("Enter Gender: ")
phone = input("Enter Phone Number: ")

query = """
INSERT INTO passengers (name, age, gender, mobile)
VALUES (%s, %s, %s, %s)
"""

cursor.execute(query, (name, age, gender, phone))
con.commit()

print("\nPassenger Registered Successfully!")

cursor.close()
con.close()
