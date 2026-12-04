# Rental Management 

rentals = []
def calculate_rentals_cost(daily_rate, days):
    return daily_rate * days 


def create_rental():
    rental_id = len(rentals) + 1
    customer = input("customer name:  ")
    equipment = input("Equipment name:  ")
    rate = float(input("Daily rate:  "))
    days = int(input("days:  "))

    total = calculate_rental_cost(rate, days)

    rentals.append({
    "id": rental_id,
    "customer": customer,
    "equipment": equipment,
    "days": days,
    "total": total, 
    "status": "Active"
    })
    print("Rental created! ID:", rental_id, "| Total:", total) 

def view_rentals():
    if len(rentals) == 0:
        print("No rentals yet.")
        return

    for item in rentals:
        print(item["id"], "-", item["customer"], "-", item["equipment"], "-", item["status"])

def return_equipment():
    target_id = int(input("Enter Rental ID: "))
    for item in rentals:
        if item["id"] == target_id:
            item["status"] = "Returned"
            print("Equipment returned!")
            return
    print("ID not found.")

def rental_menu():
    while True:
        print("\nRental Management")
        print("1. Create Rental")
        print("2. View Rentals")
        print("3. Return Equipment")
        print("4. Calculate Rental Cost")
        print("5. Exit")

        choice = input("Choose: ")

        if choice == "1":
            create_rental()
        elif choice == "2":
            view_rentals()
        elif choice == "3":
            return_equipment()
        elif choice == "4":
            r = float(input("Daily rate: "))
            d = int(input("Days: "))
            print("Total Cost:", calculate_rental_cost(r, d))
        elif choice == "5":
            break
