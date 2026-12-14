# Exercise 6: fixed version of the type confusion bug
age_text = input("Enter age: ")

try:
    age = int(age_text)
except ValueError:
    print("Please enter a whole number, e.g. 19")
else:
    age_next_year = age + 1
    print(f"Next year you will be {age_next_year}")
