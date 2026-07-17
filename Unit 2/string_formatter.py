# ==========================================================
# File Name : string_formatter.py
# Practical : Unit 2 - Username and Message Formatter
# Author    : Your Name
# Date      : DD/MM/YYYY
# Course    : FNB App Academy
#
# Description:
# This program collects a user's first name, last name,
# and a short bio. It then formats the information by
# creating a username, cleaning the bio, counting the
# number of characters, and displaying a formatted profile.
# ==========================================================


# ==========================================================
# SECTION 1: COLLECT USER INPUT
# ==========================================================
# Ask the user to enter their first name, last name,
# and a short bio. The input() function stores each
# value as a string.

first_name = input("Enter first name: ")
last_name = input("Enter last name: ")
bio = input("Enter a short bio: ")


# ==========================================================
# SECTION 2: PROCESS THE INFORMATION
# ==========================================================
# Create a username by combining the first letter of the
# first name with the user's last name. Convert everything
# to lowercase.

username = first_name[0].lower() + last_name.lower()

# Combine the first and last name and convert it to
# Title Case for proper formatting.

full_name = f"{first_name} {last_name}".title()

# Remove any extra spaces from the beginning and end
# of the bio.

clean_bio = bio.strip()

# Replace "I am" with "I'm" to make the bio read
# more naturally.

bio_replaced = clean_bio.replace("I am", "I'm")

# Count the number of characters in the cleaned bio.

bio_length = len(clean_bio)


# ==========================================================
# SECTION 3: DISPLAY THE RESULTS
# ==========================================================
# Display the formatted profile using f-strings.

print(f"Username: {username}")
print(f"Full Name: {full_name}")
print(f"Bio: {clean_bio}")
print(f"Bio Length: {bio_length} characters")
print(f"Updated Bio: {bio_replaced}")


# ==========================================================
# END OF PROGRAM
# ==========================================================
# Thank you for using the Username and Message Formatter!
# ==========================================================