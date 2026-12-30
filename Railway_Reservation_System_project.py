trains = [
    {"number": 12951, "name": "Mumbai Rajdhani", "source": "Delhi", "destination": "Mumbai", "seats": 5, "fare": 1800},
    {"number": 12002, "name": "Shatabdi Express", "source": "Delhi", "destination": "Bhopal", "seats": 8, "fare": 950},
    {"number": 12301, "name": "Howrah Rajdhani", "source": "Delhi", "destination": "Kolkata", "seats": 6, "fare": 1600},
]

bookings = []
next_pnr = 1001


def show_trains():
    print("\n--- AVAILABLE TRAINS ---")
    for train in trains:
        print(
            "Train:", train["number"],
            "|", train["name"],
            "|", train["source"], "to", train["destination"],
            "| Seats:", train["seats"],
            "| Fare: Rs.", train["fare"]
        )


def search_train():
    source = input("Enter starting city: ").strip().lower()
    destination = input("Enter destination city: ").strip().lower()

    found = False
    for train in trains:
        if train["source"].lower() == source and train["destination"].lower() == destination:
            print("Train found:", train["name"], "| Train No:", train["number"])
            print("Available seats:", train["seats"], "| Fare: Rs.", train["fare"])
            found = True

    if not found:
        print("Sorry, no train found for this route.")


def book_ticket():
    global next_pnr

    show_trains()
    try:
        train_number = int(input("\nEnter train number: "))
    except ValueError:
        print("Please enter a valid train number.")
        return

    selected_train = None
    for train in trains:
        if train["number"] == train_number:
            selected_train = train
            break

    if selected_train is None:
        print("Invalid train number.")
        return

    if selected_train["seats"] <= 0:
        print("Sorry, no seats are available.")
        return

    passenger_name = input("Enter passenger name: ").strip()
    if passenger_name == "":
        print("Name cannot be empty.")
        return

    try:
        age = int(input("Enter passenger age: "))
        if age <= 0:
            print("Age must be greater than zero.")
            return
    except ValueError:
        print("Please enter age as a number.")
        return

    booking = {
        "pnr": next_pnr,
        "name": passenger_name,
        "age": age,
        "train_name": selected_train["name"],
        "train_number": selected_train["number"],
        "source": selected_train["source"],
        "destination": selected_train["destination"],
        "fare": selected_train["fare"],
    }

    bookings.append(booking)
    selected_train["seats"] -= 1

    print("\nTicket booked successfully!")
    print("Your PNR number is:", next_pnr)
    print("Passenger:", passenger_name)
    print("Train:", selected_train["name"])
    print("Fare: Rs.", selected_train["fare"])

    next_pnr += 1


def view_bookings():
    print("\n--- BOOKING DETAILS ---")
    if len(bookings) == 0:
        print("No bookings found.")
        return

    for booking in bookings:
        print(
            "PNR:", booking["pnr"],
            "| Name:", booking["name"],
            "| Age:", booking["age"],
            "| Train:", booking["train_name"],
            "| Route:", booking["source"], "to", booking["destination"],
            "| Fare: Rs.", booking["fare"]
        )


def cancel_ticket():
    try:
        pnr = int(input("Enter PNR number to cancel: "))
    except ValueError:
        print("Please enter a valid PNR number.")
        return

    for booking in bookings:
        if booking["pnr"] == pnr:
            bookings.remove(booking)

            for train in trains:
                if train["number"] == booking["train_number"]:
                    train["seats"] += 1
                    break

            print("Ticket cancelled successfully.")
            return

    print("PNR not found.")


def main():
    while True:
        print("\n====== RAILWAY RESERVATION SYSTEM ======")
        print("1. View all trains")
        print("2. Search train")
        print("3. Book ticket")
        print("4. View bookings")
        print("5. Cancel ticket")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            show_trains()
        elif choice == "2":
            search_train()
        elif choice == "3":
            book_ticket()
        elif choice == "4":
            view_bookings()
        elif choice == "5":
            cancel_ticket()
        elif choice == "6":
            print("Thank you for using Railway Reservation System!")
            break
        else:
            print("Invalid choice. Please select from 1 to 6.")


if __name__ == "__main__":
    main()
