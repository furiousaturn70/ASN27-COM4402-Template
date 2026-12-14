# Exercise 9: product cost calculator
product_name = input("Product name: ")  # str

try:
    price = float(input("Price of one item (£): "))  # float: has pence
    quantity = int(input("Quantity: "))  # int: whole items
except ValueError:
    print("Price must be a number and quantity a whole number")
else:
    total_cost = price * quantity
    print(f"You bought {quantity} of {product_name}")
    print(f"Total cost is {total_cost}")
