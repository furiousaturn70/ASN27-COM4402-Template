# Exercise 5: dynamic typing with x
x = 10
print(x, type(x))

x = "Hello"
print(x, type(x))

# x + 1 now fails because x refers to a str. Python is dynamically
# typed: the variable can change type, but it cannot add a str and an
# int together.
print(x + 1)
