# Exercise 10: style comparison
name = "Sam"
age = 19
course = "COM4402"

# Concatenation with +
# Advantage: full control over every space and character.
# Disadvantage: numbers need str(), and long lines get hard to read.
print("Hello " + name + ", you are " + str(age)
      + " and enrolled in " + course + ".")

# Commas in print()
# Advantage: no str() needed, print() converts each item for you.
# Disadvantage: print() adds a space between items, so we need sep=""
# (or an awkward layout) to get "Sam," and "COM4402." right.
print("Hello ", name, ", you are ", age, " and enrolled in ", course, ".",
      sep="")

# f-string
# Advantage: reads like the final sentence and handles any type.
# Disadvantage: the braces and f prefix are easy to forget at first.
print(f"Hello {name}, you are {age} and enrolled in {course}.")