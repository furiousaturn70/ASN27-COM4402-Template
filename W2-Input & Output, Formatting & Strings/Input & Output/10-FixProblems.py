# Exercise 10: rewritten program
name = input("Enter your name: ")

try:
    age = int(input("Enter your age: "))
except ValueError:
    print("Please enter your age as a whole number")
else:
    age_next_year = age + 1
    print(f"Hello {name}, next year you will be {age_next_year}.")
