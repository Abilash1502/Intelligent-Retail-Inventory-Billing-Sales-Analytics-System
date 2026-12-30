items = {
    "101": ["Rice", 60, 50],
    "102": ["Milk", 50, 30],
    "103": ["Bread", 40, 8],
    "104": ["Sugar", 45, 25]
}


def view_stock():
    print("\nStock List:")
    for code in items:
        name = items[code][0]
        price = items[code][1]
        qty = items[code][2]
        if qty < 10:
            print(code, name, "Price:", price, "Qty:", qty, "(Low)")
        else:
            print(code, name, "Price:", price, "Qty:", qty)


def add_or_update():
    code = input("Enter item code: ")
    if code in items:
        add = int(input("Enter quantity to add: "))
        items[code][2] = items[code][2] + add
        print("Stock updated.")
    else:
        name = input("Enter item name: ")
        price = int(input("Enter price: "))
        qty = int(input("Enter stock qty: "))
        items[code] = [name, price, qty]
        print("Item added.")
