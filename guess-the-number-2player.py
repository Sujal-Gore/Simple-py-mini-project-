import random
print("Welcome to the \"Guesse The Correct Number\" game")
name = input("Enter your name:- ")
r = random.randint(1,100)
g = 0
count = 0
print("Guesse the number btw 1 to 100")
while (r != g):
    g = int(input(f"Gueese the number  {name}: "))
    count += 1
    if g == r :
        print(f"{name},You guesse it right")
    elif g < r :
        print(f"Your gueese is lower,{name}\nTry again")
    elif g > r :
        print(f"Your gueese is higher,{name}\nTry again")

    else:
        print(f"{name},you guesse is wrong")
print(f"{name},you take {count} guesse")           
print(' ')
print('player 2')
name2 = input("Enter your name:- ")
r = random.randint(1,100)
g = 0
count2 = 0
print("Guesse the number btw 1 to 100")
while (r != g):
    g = int(input(f"Gueese the number  {name2}: "))
    count2 += 1
    if g == r :
        print(f"{name2},You guesse it right")
    elif g < r :
        print(f"Your gueese is lower,{name2}\nTry again")
    elif g > r :
        print(f"Your gueese is higher,{name2}\nTry again")

    else:
        print(f"{name2},you guesse is wrong")
print(f"{name2},you take {count2} guesse")    
if count == count2:
    print('Its draw')    
elif count > count2 :
    print(f'{name2} win')   
else :
    print(f'{name} win ')
    
    
    
    
