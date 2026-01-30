"""The computer randomly generates a number. The user enters a number, and the computer will
tell you if you are too high, or too low. Then you keep guessing until you guess the number.
What will you use: Random, Integer, Input/Output, Print, while (loop), if/elif/else"""

import random

number = int(input("Enter your number: "))
generated = random.randint(1, 10)
while generated != number:
    if generated < number:
        print("you are too high")
        number = int(input("Enter your number: "))
    elif generated > number:
        print("you are too low")
        number = int(input("Enter your number: "))
    else:
        print("your number is out of range")
print("you are right")