import re

print("===== Password Strength Checker =====")

password = input("Enter your password: ")

strength = 0

if len(password) >= 8:
    strength += 1

if re.search(r"[A-Z]", password):
    strength += 1

if re.search(r"[a-z]", password):
    strength += 1

if re.search(r"[0-9]", password):
    strength += 1

if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    strength += 1

print("\nPassword Analysis")
print("------------------")
print("Length:", len(password))

if strength <= 2:
    print("Password Strength: Weak")
elif strength == 3 or strength == 4:
    print("Password Strength: Medium")
else:
    print("Password Strength: Strong")