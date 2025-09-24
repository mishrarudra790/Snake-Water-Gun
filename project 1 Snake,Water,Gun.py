import random
'''1 for snake
-1 for water
0 for gun'''
computer = random.choice([-1, 0, 1])
you = input("Enter your choice: ")
youDict = {"s": 1, "k": -1, "g": 0}
reverseDict = {1: "Snake", -1: "Water",0: "Gun"}

you = youDict[you]
# now we have 2 number computer and you.
print(f"You choose {reverseDict[you]}\ncomputer choose {reverseDict[computer]}")
if(computer == you):
    print("It's a draw")
else:
      if(computer ==-1 and you == 1):
        print("You Win!")
      elif(computer ==-1 and you == 0):
        print("You Lose!")
      elif (computer == 1 and you == -1):
        print("You Lose!")
      elif (computer == 1 and you == 0):
         print("You win!")
      elif (computer == 0 and you == -1):
        print("You Win!")
      elif (computer == 0 and you == 1):
        print("You Lose!")
      else:
        print("Something went wrong")
