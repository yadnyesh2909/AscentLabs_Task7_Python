
import random
import string

# Password Strength Checker
def check_password():

    password = input("Enter your password: ")
    score = 0

    if len(password) >= 8:
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if any(c in string.punctuation for c in password):
        score += 1

    if score <= 1:
        print("Weak Password")
    elif score <= 3:
        print("Medium Password")
    else:
        print("Strong Password")


# Password Generator
def generate_password():

    length = int(input("Enter password length: "))

    characters = string.ascii_letters + string.digits + string.punctuation

    password = ""

    for i in range(length):
        password += random.choice(characters)

    print("Generated Password:", password)


# Main Menu
while True:

    print("\n1. Check Password")
    print("2. Generate Password")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        check_password()

    elif choice == "2":
        generate_password()

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
