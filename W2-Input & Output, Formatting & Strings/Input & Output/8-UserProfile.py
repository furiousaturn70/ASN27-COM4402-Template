# Exercise 8: user profile program
name = input("Enter your name: ")

try:
    age = int(input("Enter your age: "))
    height = float(input("Enter your height in metres: "))
except ValueError:
    print("Age must be a whole number and height a number, e.g. 1.75")
else:
    age_plus_one = age + 1
    print(f"Hello {name}")
    print(f"Next year you will be {age_plus_one}")
    print(f"Your height is {height} metres")
    print(type(age), type(height))
