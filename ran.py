import random

lst = [1,2,3,4,5,6,7,8,9,10]
r = random.choice(lst)

i = True

while i == True:
    a = int(input("Enter your guess (1-10): "))

    if a < 1 or a > 10:
        print("enter valid value (1-10)")
    elif a > r:
        print("try lower")
    elif a < r:
        print("try higher")
    else:
        print("correct")
        i = False