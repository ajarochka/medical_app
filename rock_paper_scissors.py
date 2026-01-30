"""Rock Paper Scissors (or RPS) is one of my favorite Python projects for beginners.
It’s simple enough but still challenging since you need to think about how to turn the game
rules into logic for the program.
The rules are simple:
Paper wins over rock
Rock wins over scissors
Scissors win over paper
Have your program generate a random answer for the computer – but don’t display it.
Then, ask the player for their answer."""
import random

options = ['paper', 'rock', 'scissors']
computer_choice = random.choice(options)
your_choice = input('enter your option: ')
if (computer_choice == 'paper' and your_choice == 'rock') or (computer_choice == 'rock' and your_choice == 'scissors') or (computer_choice == 'scissors' and your_choice == 'paper'):
    print("computer's choice is", computer_choice)
    print('you lost')
elif (computer_choice == 'rock' and your_choice == 'paper') or (computer_choice == 'scissors' and your_choice == 'rock') or (computer_choice == 'paper' and your_choice == 'scissors'):
    print("computer's choice is", computer_choice)
    print('you won')
else:
    print('you are even')
