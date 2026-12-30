from inventory import view_stock, add_or_update
from sales import buy_item, sales_summary
from backup import backup_sales


def main():
    while True:
        print("\n1. View Stock")
        print("2. Add or Update Item")
        print("3. Buy Item & Print Bill")
        print("4. Sales Summary")
        print("5. Backup Sales (Zip)")
        print("6. Exit")

        ch = input("Enter choice: ")

        if ch == "1":
            view_stock()
        elif ch == "2":
            add_or_update()
        elif ch == "3":
            buy_item()
        elif ch == "4":
            sales_summary()
        elif ch == "5":
            backup_sales()
        elif ch == "6":
            print("Exiting program.")
            break
        else:
            print("Wrong choice. Try again.")


if __name__ == "__main__":
    main()
