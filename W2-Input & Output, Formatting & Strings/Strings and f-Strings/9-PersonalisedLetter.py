# Exercise 9: personalised letter
name = input("Name: ").strip().title()
course = input("Course: ").strip().upper()

try:
    year = int(input("Year of study: "))
except ValueError:
    print("Year must be a whole number, e.g. 1")
else:
    letter = f"""Dear {name},
Welcome to year {year} of your studies on {course}.
We hope you enjoy the module and look forward to seeing you in class.
Best wishes, the {course} teaching team"""
    print(letter)