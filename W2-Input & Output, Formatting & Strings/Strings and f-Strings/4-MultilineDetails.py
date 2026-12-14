# Exercise 4: multi-line details with \n
name = input("Name: ")

try:
    age = int(input("Age: "))
except ValueError:
    print("Age must be a whole number")
else:
    course = "COM4402"
    print(f"Your details:\nName: {name}\nAge: {age}\nCourse: {course}")