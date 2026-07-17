#Creating a professional system email generator

first = input("Enetr your first name: ").strip()
last = input("Enter your last name: ").strip()

username = f"{first[0]}{last}"
print(f"Your email is: {username.lower()}@connect.ac.za")