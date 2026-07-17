# Secure Password Hint Tool

# ==========================================================
# SECTION 1: COLLECT USER INPUT
# ==========================================================

# Ask the user to enter their secret password
password = input("Enter your secret password: ")

# ==========================================================
# SECTION 2: PROCESS THE PASSWORD
# ==========================================================

# Remove any accidental spaces at the beginning or end
password = password.strip()

# Get the first and last letters of the password
first_letter = password[0]
last_letter = password[-1]

# ==========================================================
# SECTION 3: DISPLAY THE RESULTS
# ==========================================================

# Display a secure hint using an f-string and uppercase letters
print(f"Your password hint: It starts with {first_letter.upper()} and ends with {last_letter.upper()}")