# Rock, Paper, Scissors game 

import random

print("Rock, Paper, Scissors Game")
print("Press : r for Rock | p for Paper | s for Scissors")

# Computers choice
computer = random.choice([0,1,2]) # 0 for Rock, 1 for Paper, 2 for Scissors

# Players choice 
yourstr = input("Enter your choice : ")
yourdict = {"r" : 0, "p" : 1, "s" : 2}

if yourstr not in yourdict :
    print("Invalid Choice Entered !!")
else :
    you = yourdict[yourstr]

    print(f"You Choose {you}, ( 0 for Rock, 1 for Papers, 2 for Scissors ) ")
    print(f"Computer Choose {computer}, ( 0 for Rock, 1 for Papers, 2 for Scissors ) ")

    # game rules and winner declaration 
    if (computer == you) :
        print("Its a draw ")
    elif (computer == 0 and you == 1) or (computer == 1 and you == 2) or (computer == 2 and you == 0) :
        print("You won :) ")
    else :
        print("Computer won !!")