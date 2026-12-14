# Exercise 7: safe division with message
try:
    first = float(input("First number: "))
    second = float(input("Second number: "))
except ValueError:
    print("Please enter numbers only")
else:
    if second == 0:
        print("Error: cannot divide by zero")
    else:
        result = first / second
        print(f"{first} divided by {second} is {result}")