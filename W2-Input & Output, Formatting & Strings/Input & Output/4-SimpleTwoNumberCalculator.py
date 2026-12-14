# Exercise 4: simple two-number calculator
try:
    first = float(input("Enter the first number: "))
    second = float(input("Enter the second number: "))
except ValueError:
    print("Please enter numbers only, e.g. 2 or 2.5")
else:
    total = first + second
    product = first * second
    print(f"The sum is {total}")
    print(f"The product is {product}")
    print(type(total), type(product))
