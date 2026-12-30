from inventory import items

sales_list = []
total_money = 0


def buy_item():
    global total_money
    cust = input("Enter customer name: ")
    code = input("Enter item code: ")

    if code in items:
        qty = int(input("Enter quantity: "))
        if qty <= 0:
            print("Enter a valid quantity.")
        elif qty > items[code][2]:
            print("Not enough stock.")
        else:
            name = items[code][0]
            price = items[code][1]
            amount = price * qty

            if amount >= 500:
                discount = amount * 0.10
            elif amount >= 200:
                discount = amount * 0.05
            else:
                discount = 0

            final_bill = amount - discount
            items[code][2] = items[code][2] - qty
            total_money = total_money + final_bill

            print("\n--- Customer Bill ---")
            print("Customer:", cust)
            print("Item:", name)
            print("Qty:", qty)
            print("Amount:", amount)
            print("Discount:", discount)
            print("Final Bill:", final_bill)

            line = cust + " bought " + str(qty) + " " + name
            line = line + " - Rs." + str(final_bill)
            sales_list.append(line)
    else:
        print("Item not found.")


def sales_summary():
    print("\n--- Sales Summary ---")
    if len(sales_list) == 0:
        print("No sales yet.")
    else:
        print("Total Bills:", len(sales_list))
        print("Total Sales Amount: Rs.", total_money)
        print("Recent Sales:")
        for s in sales_list:
            print("-", s)
