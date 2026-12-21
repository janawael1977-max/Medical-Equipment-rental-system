# Medical Equipment & Home Care Rental System
# Main Menu / System Integration
from equipment import equipment_menu
from customers import customers_menu
from rentals import rental_menu
from payments import payment_menu
from sterilization import sterilization_menu
from delivery import delivery_menu
from reports import reports_menu


def main():
    menus = {"1": equipment_menu, "2": customers_menu, "3": rental_menu,
             "4": payment_menu, "5": sterilization_menu,
             "6": delivery_menu, "7": reports_menu}
    print("Welcome to Medical Equipment Rental System")
    while True:
        print("\n===== Main Menu =====")
        print("1. Equipment")
        print("2. Customers")
        print("3. Rentals")
        print("4. Payments")
        print("5. Sterilization")
        print("6. Home Delivery")
        print("7. Reports")
        print("0. Exit")
        choice = input("Choose: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        elif choice in menus:
            menus[choice]()
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()




