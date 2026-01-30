correct = 'IndyPy'
tries = 0
keepgoing = True
while keepgoing:
    tries += 1
    print('try #', tries)

    guess = input('Enter password: ')
    if guess == correct:
        print("that's correct!")
        keepgoing = False
    elif tries >=3:
        print('too many wrong tries.')
        keepgoing = False