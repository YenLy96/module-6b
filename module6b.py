#7.1
# The seasons are stored in a tuple as strings
seasons = ("winter", "spring", "summer", "autumn")

month_number = int(input("Enter the number of a month (1-12): "))

# December (12), January (1), and February (2) belong to winter
# By dividing by 3 and handling December separately, we map to the tuple index
if month_number in (12, 1, 2):
    season = seasons[0]
elif month_number in (3, 4, 5):
    season = seasons[1]
elif month_number in (6, 7, 8):
    season = seasons[2]
else:
    season = seasons[3]

print(f"The corresponding season is: {season}")

#7.2
names_set = set()

while True:
    name = input("Enter a name (leave empty to stop): ")

    if name == "":
        break

    if name in names_set:
        print("Existing name")
    else:
        print("New name")
        names_set.add(name)

print("\nList of names entered:")
for n in names_set:
    print(n)

    #7.3
    airports = {}

    while True:
        print("\nOptions:")
        print("1. Enter a new airport")
        print("2. Fetch airport information")
        print("3. Quit")

        choice = input("Choose an option (1, 2, or 3): ")

        if choice == "1":
            icao = input("Enter the ICAO code: ").upper()
            name = input("Enter the airport name: ")
            airports[icao] = name
            print(f"Airport {icao} saved.")

        elif choice == "2":
            icao = input("Enter the ICAO code to fetch: ").upper()
            if icao in airports:
                print(f"The name of the airport is: {airports[icao]}")
            else:
                print("Airport not found in the system.")

        elif choice == "3":
            print("Program ended.")
            break
        else:
            print("Invalid choice, please try again.")