# Rock Paper Scissors game

import random

computer = random.choice([1,0,-1])
youstr = input("Enter your choice : ")
youstr = youstr.lower()
youdict = {"rock":1, "paper":0, "scissors":-1 }
reversedict = {1:"rock", 0:"paper", -1:"scissors"}

if youstr not in youdict:
    print("Invalid choice! Please choose rock, paper, or scissors.")
    exit()

you = youdict[youstr]

print(f"You chose = {reversedict[you]}\nComputer chose = {reversedict[computer]}")

if(computer==you):
    print("It,s a draw")

if(computer-you== -2 or computer-you== 1):
    print("You Won!")

elif(computer-you== -1 or computer-you== 2):
     print("You Lose!")