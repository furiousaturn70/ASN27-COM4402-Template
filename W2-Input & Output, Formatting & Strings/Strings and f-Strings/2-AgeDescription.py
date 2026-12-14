# Exercise 2: age description
try:
    age = int(input("Enter your age: "))
except ValueError:
    print("Please enter a whole number")
else:
    # Commas: print() converts age for us and adds a space between items
    print("You are", age, "years old.")

    # f-string: the code reads like the output, so it is easier to
    # read and change later
    print(f"You are {age} years old.")