# Note !! 

# This is fine as a practice project.
# It teaches you functions, strings, random generation, and user input.
# You learn the core logic behind URL shortening.

# Limitations:
# The generated URL is not real; you can’t open it in a browser.
# No storage or redirection mechanism exists.

import random
import string

# Generate a random short code
def generate_short_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

# Shorten the URL
def shorten_url(long_url):
    code = generate_short_code()
    short_url = f"http://sho.rt/{code}"
    return short_url

# ------------------------------
# User input
# ------------------------------
long_url = input("Enter the URL to shorten: ")
short_url = shorten_url(long_url)
print("Shortened URL:", short_url)
