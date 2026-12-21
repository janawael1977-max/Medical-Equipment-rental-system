# Reports and Statistics
from database import load_data
from equipment import load_equipment
from customers import list_customers


def equipment_report():
    items = load_equipment()
    print("Equipment types:", len(items))
    print("Available units:", sum(i["quantity"] for i in items))
    for i in items:
        if i["quantity"] == 0:
            print("Out of stock:", i["name"])


def customer_report():
    print("Total customers:", len(list_customers()))


def rental_report():
    rentals = load_data("rentals.json")
    active = [r for r in rentals if r["status"] == "Active"]
    print("Total rentals:", len(rentals))
    print("Active:", len(active))
    print("Returned:", len(rentals) - len(active))


def revenue_report():
    rentals = load_data("rentals.json")
    payments = load_data("payments.json")
    print("Total rental value:", round(sum(r["total"] for r in rentals), 2), "EGP")
    print("Total paid:", round(sum(p["amount_paid"] for p in payments), 2), "EGP")
    print("Remaining on invoices:",
          round(sum(p["remaining_amount"] for p in payments), 2), "EGP")


def reports_menu():
    reports = {"1": equipment_report, "2": customer_report,
               "3": rental_report, "4": revenue_report}
    while True:
        print("\nReports and Statistics")
        print("1. Equipment Report")
        print("2. Customer Report")
        print("3. Rental Report")
        print("4. Revenue Report")
        print("5. Back")
        choice = input("Choose: ").strip()
        if choice == "5":
            break
        elif choice in reports:
            reports[choice]()
        else:
            print("Invalid choice!")



