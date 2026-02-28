import random
import string

def generate_password(length):
    # Mandatory character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special_chars = string.punctuation

    # Ensure password contains at least one from each category
    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
        random.choice(special_chars)
    ]

    # Combine all characters
    all_characters = lowercase + uppercase + digits + special_chars

    # Fill remaining length
    for _ in range(length - 4):
        password.append(random.choice(all_characters))

    # Shuffle to avoid predictable pattern
    random.shuffle(password)

    return ''.join(password)

# Main program
try:
    length = int(input("Enter desired password length (minimum 10): "))

    if length < 10:
        print("❌ Password length must be at least 10 characters.")
    else:
        generated_password = generate_password(length)
        print("\n✅ Generated Strong Password:")
        print(generated_password)

except ValueError:
    print("❌ Invalid input! Please enter a numeric value.")
