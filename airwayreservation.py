import pandas as pd
import matplotlib.pyplot as plt

print("=" * 45)
print("      WELCOME TO VISTARA AIRLINES")
print("=" * 45)
print()
input("Press Enter to continue...")

print()
print("1. Book Flight")
print("2. Cancel Flight")
print("3. View Flight Schedule")
print()

choice = int(input("Enter your choice (1/2/3): "))

if choice == 1:

    print()
    print("── FLIGHT BOOKING ──")
    print()

    n = int(input("Number of passengers: "))
    names   = []
    ages    = []
    genders = []

    for i in range(n):
        print(f"\nPassenger {i+1}:")
        names.append(input("  Name   : "))
        ages.append(input("  Age    : "))
        genders.append(input("  Gender : "))

    print()
    print("Trip Type:")
    print("1. One Way")
    print("2. Round Trip")
    trip = int(input("Enter choice (1/2): "))

    print()
    origin  = input("From (City)               : ")
    dest    = input("To   (City)               : ")
    dep     = input("Departure Date (DD/MM/YY) : ")

    if trip == 2:
        ret = input("Return Date    (DD/MM/YY) : ")
    else:
        ret = "N/A"

    print()
    print("Travel Class:")
    print("1. Economy")
    print("2. Premium Economy")
    print("3. Business")
    print("4. First Class")
    cl = int(input("Enter choice (1/2/3/4): "))

    if cl == 1:
        travel_class = "Economy"
    elif cl == 2:
        travel_class = "Premium Economy"
    elif cl == 3:
        travel_class = "Business"
    else:
        travel_class = "First Class"

    print()
    print("Food Preference:")
    print("1. Veg    (Rs. 200 per person)")
    print("2. Non-Veg(Rs. 300 per person)")
    food_choice = int(input("Enter choice (1/2): "))

    if food_choice == 1:
        food       = "Veg"
        food_price = 200
    else:
        food       = "Non-Veg"
        food_price = 300

    total_food_cost = food_price * n
    print(f"\nTotal food charge: Rs. {total_food_cost}")

    print()
    print("Payment Method:")
    print("1. Credit / Debit Card")
    print("2. Bank Transfer")
    pay = int(input("Enter choice (1/2): "))

    if pay == 1:
        input("Enter Card Number : ")
        input("Enter OTP         : ")
    else:
        input("Enter User ID  : ")
        input("Enter Password : ")
        input("Enter OTP      : ")

    print()
    print("Processing payment...")
    print("Transaction Successful!")

    input("\nPress Enter to get your tickets...")
    print()
    print("=" * 45)
    print(f"  Total Passengers: {n}")
    print("=" * 45)

    for i in range(n):
        print(f"\n  Ticket {i+1}")
        print(f"  Name        : {names[i]}")
        print(f"  Age         : {ages[i]}")
        print(f"  Gender      : {genders[i]}")
        print(f"  From        : {origin}")
        print(f"  To          : {dest}")
        print(f"  Departure   : {dep}")
        print(f"  Return      : {ret}")
        print(f"  Class       : {travel_class}")
        print(f"  Food        : {food}")
        print("  " + "-" * 38)

    print()
    print("  THANK YOU! ENJOY YOUR JOURNEY!")

elif choice == 2:

    print()
    print("── CANCELLATION SYSTEM ──")
    print()
    print("Before cancelling, would you like to see:")
    print("1. Fare Comparison Chart")
    print("2. Services Comparison Chart")

    graph = int(input("Enter choice (1/2): "))

    try:
        if graph == 1:
            df = pd.read_csv('fares.csv')
            df.plot(kind='bar', x='Fname', y='Fare', color='blue')
            plt.title('Fare Comparison')
            plt.show()
        else:
            df = pd.read_csv('services.csv')
            df.plot(kind='line', x='Name', y='Services(out of 10)', color='green')
            plt.title('Services Comparison')
            plt.show()
    except:
        print("(Chart file not found, skipping graph)")

    print()
    confirm = input("Do you still want to cancel? (YES / NO): ")

    if confirm.upper() == "YES":
        input("Enter PNR Number : ")
        input("Enter Your Name  : ")
        print()
        print("Cancellation Successful!")
        print("Hope to see you again soon!")
    else:
        print()
        print("Great! ENJOY YOUR JOURNEY!")

else:

    input("\nPress Enter to view flight schedule...")

    try:
        df = pd.read_csv('airline.csv')
        print()
        print(df.to_string(index=False))
    except:
        print("Flight schedule file (airline.csv) not found.")
        print("Please place it in the same folder as this script.")

print()
print("Thank you for using Vistara Airlines!")
