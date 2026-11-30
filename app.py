
import random

secret = random.randint(1, 20)

attempts = 0

with open("record.txt", ("r")) as record_file:
    record = int(record_file.read())
    print("Welcome to the game!")
    print(f"Current best score: {record} attempts" )



secret_not_found = True


while True:
    guess = int(input("Enter your guess,numbers in range from 1 to 20:  ")) 
    attempts += 1
   

    if secret == guess:
        print("Congratulations!!!")
        print(f"Attempts needed: {attempts} ")

        if attempts < record:
            with open("record.txt", "w") as record_file:
                record_file.write(str(attempts))

        break

    elif secret > guess:
        print("Your guess is not correct... Try something bigger!")

    elif secret < guess: 
        print("Your guess is not correct... Try something smaller!")    

    else:
        print("Sorry, your guess is not correct. Try your luck again!")