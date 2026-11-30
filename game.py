
import datetime
import random
import json

secret = random.randint(1,30)
attempts = 0

print("GUESS THE SECRET NUMBER!")
username= input("Enter your username: ")

with open("history.json", "r") as history_file:
    game_list = json.loads(history_file.read())

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if secret == guess:
        
        game_list.append({"attempts": attempts, "date": str(datetime.datetime.now()), "username": username, "secret_number": secret})

        with open("history.json", "w") as history_file:
            history_file.write(json.dumps(game_list))
            
        
        
        
        print(f"Bravo {username}! Attempts needed: {attempts}")
        break
        
    elif secret > guess:
        print("Wrong,try bigger numbers...")

    elif secret < guess:
        print("Wrong,try smaller numbers")

