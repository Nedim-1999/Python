
total_tip = float(input("Total tips today : "))

waiters = int(input("How many waiters worked today?"))

kitchen_staff=int(input("How many kitchen staff worked today?"))

kitchen_procent = int(input("The tip procent is:"))

kitchen_share = (total_tip * kitchen_procent) / 100

waiter_tip = total_tip - kitchen_share

per_waiter = waiter_tip / waiters

per_kitchen_staff = kitchen_share / kitchen_staff

print("Tips per waiter", per_waiter ,"Euro") 

print("Tips per kitchen staff", per_kitchen_staff , "Euro") 

