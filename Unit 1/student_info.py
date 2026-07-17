# Ask the user for their details
first_name = input("Enter your first name: ")
surname = input("Enter your surname: ")
age = int(input("Enter your age: "))
favourite_number = float(input("Enter your favourite number: "))

# Join the first name and surname together
full_name = f"{first_name} {surname}"

# Calculate age in months
age_in_months = age * 12

# Round the favourite number to 2 decimal places
rounded_number = round(favourite_number, 2)

# Display the results
print(f"\nWelcome, {full_name}!")
print("Name in uppercase:", full_name.upper())
print("Name in title case:", full_name.title())
print("Age in months: {age_in_months}")
print(f"Favourite number: { rounded_number}")

# Show the data types
print("\n======================")
print("DATA TYPES")
print("======================")
print(f"First name: {type(first_name)}")
print("Surname:", type(surname))
print("Age:", type(age))
print("Favourite number:", type(favourite_number))

