temperature = 15
# A temperature variable is set and stored

if temperature > 30:
    # An if statement is used as a first condition
    print("It's warm")
    print("Drink water")
elif temperature > 20:
    # An elif statement is used as a second condition
    print("It's nice")
else:
    # An else statement is used as a final condition for the loop
    print("It's cold")
print("Done")
# This line will print regardless as it is outside of all three conditions

age = 22
# An age of 22 is stored in a variable

message = "Eligible" if age >= 18 else "Not eligible"
# A variable is used to store a conditional statement
print(message)
# The message is printed and the output depends on the age value

if 18 <= age < 65:
    print("Eligible")


high_income = False
good_credit = True
student = True
# Variables contain boolean information

if high_income and good_credit:
    print("Eligible")
    # Both conditions would have to be true for the person to be eligible
else:
    print("Not eligible")

if high_income or good_credit:
    print("Eligible")
    # Either one of the statements are needed to be true to be eligible

if not student:
    print("Eligible")
    # As student is true, it will not print eligible

high_income2 = False
good_credit2 = True
Student_1 = False

if (high_income2 or good_credit2) and not Student_1:
    # Either one of the statements in brackets can be True
    # The second statement, however has to be true to pass
    print ("Eligible")
else:
    print("Not eligible")


for number in range(3):
    print("Attempt", number + 1)
    # Will print attempt 3 times with a number next to it starting from 1

for number in range(1,4):
    print("Attempt", number)
    # Runs the same code, just cleaner - no need to +1, it stops at 3


for number in range(1, 10, 2):
    print("Attempt", number)
    # Will repeat attempt but skip every other number - Attempt 1, 3, 5, 7...


number = 100
while number > 0:
    print(number)
    number //= 2
# Numbers will print and divide by 2 each time until it is no longer greater than 0
