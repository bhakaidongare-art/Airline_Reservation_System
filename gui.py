
import tkinter as tk
import subprocess
import sys
import os

root = tk.Tk()
root.title("Airline Reservation System")
root.geometry("700x600")
root.configure(bg="#EAF2F8")

def open_page(file_name):
    file_path = os.path.join(os.path.dirname(__file__), file_name)
    subprocess.Popen(
        ["cmd.exe", "/k", sys.executable, file_path],
        creationflags=subprocess.CREATE_NEW_CONSOLE
    )

def exit_app():
    root.destroy()

# Header
header = tk.Frame(root, bg="#123456", height=130)
header.pack(fill="x")

tk.Label(
    header,
    text="✈ AIRLINE RESERVATION",
    font=("Arial", 25, "bold"),
    fg="white",
    bg="#123456"
).pack(pady=(25, 5))

tk.Label(
    header,
    text="FLIGHT BOOKING MANAGEMENT SYSTEM",
    font=("Arial", 11),
    fg="white",
    bg="#123456"
).pack()

# Main section
tk.Label(
    root,
    text="Welcome!",
    font=("Arial", 22, "bold"),
    bg="#EAF2F8",
    fg="#123456"
).pack(pady=20)

button_frame = tk.Frame(root, bg="#EAF2F8")
button_frame.pack()

buttons = [
    ("Search Flight", "search_flight.py"),
    ("Register Passenger", "passenger.py"),
    ("Book Ticket", "booking.py"),
    ("View Booking", "view_booking.py"),
    ("Cancel Ticket", "cancel_ticket.py"),
    ("Admin Dashboard", "admin_dashboard.py")
]

for text, file_name in buttons:
    tk.Button(
        button_frame,
        text=text,
        font=("Arial", 13, "bold"),
        bg="#2471A3",
        fg="white",
        activebackground="#154360",
        activeforeground="white",
        width=25,
        height=2,
        cursor="hand2",
        command=lambda f=file_name: open_page(f)
    ).pack(pady=6)

tk.Button(
    root,
    text="EXIT",
    font=("Arial", 12, "bold"),
    bg="#C0392B",
    fg="white",
    width=15,
    height=2,
    command=exit_app
).pack(pady=20)

root.mainloop()

