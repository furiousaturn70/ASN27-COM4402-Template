# Exercise 2: name and age sentence
name = input("What is your name? ")
age = input("How old are you? ")
print(f"Hello {name}, you are {age} years old.")
print(type(age))

# age is a str (text), because input() always returns a string.
# "19" + 1 raises a TypeError, so we cannot do maths with age until
# we convert it with int().
