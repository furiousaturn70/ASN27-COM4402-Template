# Exercise 3: age next year (type conversion)
name = input("What is your name? ")
age_text = input("How old are you? ")

try:
    age = int(age_text)
except ValueError:
    print("Please enter your age as a whole number, e.g. 19")
else:
    age_next_year = age + 1
    print(f"Hello {name}, you are {age} years old.")
    print(f"Next year you will be {age_next_year}")

# Without int(), age + 1 raises:
# TypeError: can only concatenate str (not "int") to str
