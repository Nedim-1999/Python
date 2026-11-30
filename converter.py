
# Greeting and describing the function
print("Welcome to UNIT CONVERTER!")
print("Here you can convert kilometers into miles.")

while True:
    kms = input("Enter kilometers:")


    kms = float(kms.replace(",", "."))
    # Convert string into float

    miles = kms * 0.621371
    print(f"{kms} kilometers is {miles} miles.")

    choice = input("Would you like to do another conversion (Y/N) ? ")

    if choice == "N" or choice == "n" or choice == "NO" or choice == "no":
        print("Thank you and goodbye!")
        break


