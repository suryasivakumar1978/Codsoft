import random
import string

print("PASSWORD GENERATOR")

length = int(input("Enter password length: "))

use_letters = input("Include letters? (y/n4): ")
use_digits = input("Include digits? (y/n): ")
use_symbols = input("Include symbols? (y/n): ")

chars = ""

if use_letters == "y":
    chars += string.ascii_letters
if use_digits == "y":
    chars += string.digits
if use_symbols == "y":
    chars += string.punctuation

if chars == "":
    print("Please select at least one option")
else:
    password = "".join(random.choice(chars) for _ in range(length))
    print("Generated Password:", password)