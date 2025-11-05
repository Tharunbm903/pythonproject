import random
def dice_game():
    print("welcom to the die rolling")
    while True:
        a=input("can we roll the die(y/n):").lower()
        if a=="y":
            b=random.randint(1,6)
            c=random.randint(1,6)
            print(f"the roll thdie:{b}and{c}")
        elif a=="n":
            print("try next time:")
            break
        else:
            print("invalid of tyr batter time:")
dice_game()
    
