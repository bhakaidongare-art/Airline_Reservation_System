
import subprocess
import sys

while True:

    print("\n===== AIRLINE RESERVATION SYSTEM =====")
    print("1. Search Flight")
    print("2. Register Passenger")
    print("3. Book Ticket")
    print("4. View Booking")
    print("5. Cancel Ticket")
    print("6. Admin Dashboard")
    print("7. Exit")

    choice = input("\nEnter Your Choice: ")

    if choice == "1":
        subprocess.run([sys.executable, "search_flight.py"])

    elif choice == "2":
        subprocess.run([sys.executable, "passenger.py"])

    elif choice == "3":
        subprocess.run([sys.executable, "booking.py"])

    elif choice == "4":
        subprocess.run([sys.executable, "view_booking.py"])

    elif choice == "5":
        subprocess.run([sys.executable, "cancel_ticket.py"])

    elif choice == "6":
        subprocess.run([sys.executable, "admin_dashboard.py"])

    elif choice == "7":
        print("Thank You for Using Airline Reservation System!")
        break

    else:
        print("Invalid Choice! Try Again.")

