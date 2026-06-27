import random
import string

print("Welcome to My Random Password Generator")
print("——————————————")

while True:
    try:
        length = int(input("\nEnter desired password length (minimum 8): "))
        if length < 8:
            print("Password must be at least 8 characters. Try again. ")
            continue
        break
    except ValueError:
        print("Invalid input. Please enter a number. ")

# Build the character pool
letters = string.ascii_letters  
digits = string.digits          
symbols = string.punctuation    

all_characters = letters + digits + symbols

# Guarantee at least one of each character type
password_list = [
random.choice(letters),
random.choice(digits),
random.choice(symbols),
]

# Fill the rest randomly
for _ in range(length - 3):
    password_list.append(random.choice(all_characters))

# Shuffle so the guaranteed characters aren’t always at the start
random.shuffle(password_list)

password = "".join(password_list)

print("\n Generated Password:", password)
print(f"Length: {len(password)} characters")
print("\nTip: Store your password somewhere safe")