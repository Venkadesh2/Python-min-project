import random
# import dice_roler
number=random.randint(1,100)
print('*'*20)
print("Welcome To Number Guess Game")
print('*'*20)
while True:
    
    user=input("Guess the number between 1 to 100 : ")

    if number>int(user):
        print('Is to low')
    elif number<int(user):
        print('Is to high')
    elif number==int(user):
        print("Your won")
        break
    else:
        print("Invalid number ")
# just for checking 
