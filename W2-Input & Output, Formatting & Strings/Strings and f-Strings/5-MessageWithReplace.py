# Exercise 5: message customiser with .replace()
template = "Hello NAME, welcome to COURSE."

name = input("Your name: ").strip()
course = input("Your course: ").strip()

message = template.replace("NAME", name).replace("COURSE", course)
print(message)