import random
while True:
    dice1=random.randint(1,6)
    print()
    print('*'*20)
    print('Welcome To Dice Roller Game')
    print('*'*20)
    print()
    user=input("Roll the dice ? Y/N :").upper()
    if user=='N':
        print("Thankyou for Playing")
        break
    elif user=='Y':
        print()
        print(dice1)
       
    else:
        print('Invalid data Try again')

