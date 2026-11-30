
x = int(input("Enter the first number: "))

operation = input("Enter your arithmetric operation(+, -, *, /):")

y = int(input("Enter second number: "))

if operation == "+":
    result = x + y
    print(f"Result of the operation {x} {operation} {y} je {result}")

elif operation == "-":
    result = x - y
    print(f"Result of the operation {x} {operation} {y} je {result}")
   

elif operation == "*":
    result = x * y 
    print(f"Result of the operation {x} {operation} {y} je {result}")
 

elif operation == "/":
    result = x / y
    print(f"Result of the operation {x} {operation} {y} je {result}")

else:
    print("Something went wrong, try again")