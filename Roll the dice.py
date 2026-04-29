import random

# Loop
while True:
      choice = input ("Do you want to roll the dice? (y/n): ").lower()
      if choice == "y":
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        print(f"({dice1}, {dice2})")
      elif choice == "n":
        print ("Thanks for playing!")
        break
else:
      print ("Invalid choice!")

# Ask : Roll the dice?
# If user enter y
#   Generate two random numbers
#   Print them
# If user enters n
#   Print a thank you message
#   Terminate
#Else
#   Print invalid choice
