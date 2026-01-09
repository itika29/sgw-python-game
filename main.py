'''
snake -> -1
gun -> 0
water -> 1
'''
import random
import os
win=0
lose=0
for i in range(0,3):
   
    computer = random.choice([-1,0,1]) # computer's choice in num
    youStr= input("enter your choice(s/g/w): ")
    dict ={"s": -1,"g": 0 ,"w":1 }
    youNum= dict[youStr] # user's choice in num
    revDict= {-1:"snake ", 0: "gun", 1 : "water"}
    print(f" your choice : {revDict[youNum]} \n computer's choice : {revDict[computer]}") # printing respective choices 
    if(computer == youNum):
        print("It's a draw")
    else: 
        if(computer == -1 and youNum== 0): # -1
            print("you win!🥳")
            win+=1
        elif (computer == -1 and youNum== 1): # -2
            print("you lose😓   ")
            lose+=1
        elif (computer == 1 and youNum== 0): # 1
            print("you lose😓")
            lose+=1
        elif (computer == 1 and youNum== -1): # 2
            print("you win!🥳")
            win+=1
        elif (computer == 0 and youNum== 1): #-1
            print("you win!🥳")
            win+=1

        elif (computer == 0 and youNum== -1): # 1
            print("you lose😓")
            lose+=1
        else:
            print("something went wrong")
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(current_dir, "score.txt")

with open (file_path,"a",encoding="utf-8") as f:
    score=win
    if(win>lose):
        f.write(f"{score} \nYou won!🥳")
    elif (win==lose):
        f.write(f"{score} \nit's a draw!🙂")
    else:
        f.write(f"{score} \nYou lose😓\nBetter luck next time")
        
 
                  

