# Exercise 8: login name normaliser
raw_username = input("Username: ")
username = raw_username.strip().lower()

print(f"Raw: '{raw_username}' Processed: '{username}'")

# Normalising means " Alice ", "ALICE" and "alice" all match the same
# stored account, so users are not locked out by a stray space or the
# Caps Lock key, and we never store two accounts that look identical.