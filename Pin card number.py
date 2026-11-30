
secret_pin = "1235"

for attempt in range (3):
    pin=input("Enter your pin number!")

    if pin == secret_pin:
        print("Correct pin!")
        break
    else:
        print("Wrong pin try again!")

