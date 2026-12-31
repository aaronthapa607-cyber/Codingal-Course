print("=== Grocery Billing Queue ===\n")

low_price_items = medium_price_items = high_price_items = customers_served = total_sales = 0
billing  = True

while billing:
    name = input("Please enter your name: ")
    item_count = int(input(f"Hello, {name}! How much items are you buying?: "))
    if item_count <= 0:
        print("Invalid item count. Please enter a positive number.")
        continue

    customer_total = 0
    item_number = 1

    while item_number <= item_count:
        item_name = input("Enter the item name: ")
        price = int(input("Enter the item price: "))
        quantity = int(input("Enter the item quantity: "))

        if price <= 0 or quantity <= 0:
            print("Invalid price or quantity. Please enter a positive number.")
            continue
    
        item_total = price * quantity
        print(f"{item_name}: {quantity} * {price} = {item_total}")
        customer_total += item_total

        if price < 50:
            low_price_items += quantity
        elif price <= 100:
            medium_price_items += quantity
        else:
            high_price_items += quantity

        item_number += 1

    customers_served += 1
    total_sales += customer_total
    print(f"Customer total: {customer_total}")

    next_customer = input("Next customer? (Yes / No): ")
    if next_customer != "Yes":
        billing = False

print("\n === Grocery Category Report ===")

for bands in range(1, 4):
    if bands == 1:
        label, total = "Low price items", low_price_items
    elif bands == 2:
        label, total = "Medium price items", medium_price_items
    else:
        label, total = "High price items", high_price_items

    if total > 0:
        print(f"{label}: {total} ", end = " ")

        for item in range(total):
             print("*", end = " ")
        print()

print(f"Customers served: {customers_served}")
print(f"Total sales: {total_sales}")
print()

print("Grocery billing closed. Goodbye!")