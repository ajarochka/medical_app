"""Write a small Python program that asks the user for a number and tells them if it is
odd or even."""
number = int(input("Enter your number: "))
if number % 2 == 0:
    print("the number is even")
else:
    print("the number is odd")