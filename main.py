

import random
# Variable called "secret", range between 1 and 20
secret = random.randint(1, 20)

attempts = 0


secret_not_found = True

# FOR (for-in) LOOP
# WHILE LOOP + keyword "BREAK"
while True:
    #User guess in a variable called guess
    guess = int(input("Enter your guess:  ")) # "16"-string -> (integer)
    attempts += 1
    #guess = int(guess) - Second way

    if secret == guess:
        print("Congratulations!!!")
        print(f"Attempts needed: {attempts} ")
        break

    elif secret > guess:
        print("Your guess is not correct... Try something bigger!")

    elif secret < guess: 
        print("Your guess is not correct... Try something smaller!")    

    else:
        print("Sorry, your guess is not correct. Try your luck again!")

