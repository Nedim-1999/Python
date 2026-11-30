#
print("Welcome to the quiz")

score = 0

answer = input("What is the capital of Austria ? ") .lower()

if answer == "vienna" :
    print("Correct answer!")
    score += 1
else:
    print("Wrong answer! The right answer is Vienna. ")

answer = input(" In which city was Mozart born ? ") .lower()

if answer == "salzburg" :
    print("Correct answer!")
    score += 1
else:
    print("Wrong answer! The right answer is Salzburg. ")
   
answer = input(" What are the colours on the austrian flag?  ") .lower().replace("-"," ")

if answer == "red white red":
    print("Correct answer!")
    score += 1
else:
    print("Wrong answer! The right answer is Red-White-Red. ")


print("Your score is:" , score)

if score == 3:
    print("Congratulations, you have answered all question correctly!!!")
elif score == 2:
    print("Congratulations, you answered only one question incorrectly!")
else:
    print("More luck next time!")

    

