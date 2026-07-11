import random
import string


def generate_password():
    print("=" * 50)
    print("        ADVANCED PASSWORD GENERATOR")
    print("=" * 50)

    # Get password length
    while True:
        try:
            length = int(input("Enter password length (minimum 4): "))
            if length >= 4:
                break
            else:
                print("Password length should be at least 4.")
        except ValueError:
            print("Please enter a valid number.")

    # User choices
    include_upper = input("Include Uppercase letters? (y/n): ").lower() == "y"
    include_lower = input("Include Lowercase letters? (y/n): ").lower() == "y"
    include_digits = input("Include Numbers? (y/n): ").lower() == "y"
    include_symbols = input("Include Special Characters? (y/n): ").lower() == "y"

    # Build character pool
    characters = ""
    password = []

    if include_upper:
        characters += string.ascii_uppercase
        password.append(random.choice(string.ascii_uppercase))

    if include_lower:
        characters += string.ascii_lowercase
        password.append(random.choice(string.ascii_lowercase))

    if include_digits:
        characters += string.digits
        password.append(random.choice(string.digits))

    if include_symbols:
        characters += string.punctuation
        password.append(random.choice(string.punctuation))

    if not characters:
        print("\nError: You must select at least one character type.")
        return

    # Fill remaining characters
    while len(password) < length:
        password.append(random.choice(characters))

    # Shuffle password
    random.shuffle(password)
    password = "".join(password)

    # Password Strength Checker
    strength = "Weak"

    if length >= 8:
        score = 0
        if include_upper:
            score += 1
        if include_lower:
            score += 1
        if include_digits:
            score += 1
        if include_symbols:
            score += 1

        if score == 4 and length >= 12:
            strength = "Very Strong"
        elif score >= 3:
            strength = "Strong"
        elif score == 2:
            strength = "Medium"

    print("\nGenerated Password :", password)
    print("Password Strength  :", strength)

    # Save password to file
    save = input("\nSave password to a file? (y/n): ").lower()

    if save == "y":
        with open("passwords.txt", "a") as file:
            file.write(password + "\n")
        print("Password saved successfully in passwords.txt")

    print("\nThank you for using Password Generator!")


if __name__ == "__main__":
    generate_password()