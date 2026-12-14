# Exercise 1: receipt with formatting
item_name = input("Item name: ")

try:
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))
except ValueError:
    print("Price must be a number and quantity a whole number")
else:
    total = price * quantity

    # Version 1: concatenation (every number must be turned into a str)
    print("You bought " + str(quantity) + " x " + item_name + " at £"
          + str(price) + " each. Total = £" + str(total))

    # Version 2: f-string
    print(f"You bought {quantity} x {item_name} at £{price} each. "
          f"Total = £{total}")