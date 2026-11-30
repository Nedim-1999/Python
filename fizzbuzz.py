
#print(15 % 5) # 15 / 5, lefover: 0, which means that 15 is dividable with 5

#print(15 % 4) # 15 / 4, 3, leftover: 3

#print(3 % 3) # 3 / 3,1,lefover :0

#print(5 % 3) # 5 / 3, lefover: 2


x = int(input(" Enter a number between 1 and 100:"))

if x >= 1 and x <= 100 :
    for number in range (1,x +1):
        if number % 3 == 0 and number % 5 == 0:
            print("fizzbuzz")
        elif number % 3 == 0:
            print("fizz")
        elif number % 5 == 0:
            print("buzz")
        else:
            print(number)