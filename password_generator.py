"""Password generator
1. length
2. uppercase or lowercase
3. numbers or symbols included
"""


import re

password = input('enter the password: ')
flag = 0
while True:
    if not len(password) >= 5:
        flag = -1
        print('the length of the password should be at least 5 symbols')
        break
    elif not re.search('[a-z]', password):
        flag = -1
        print('the password should contain lowercase letters')
        break
    elif not re.search('[A-Z]', password):
        flag = -1
        print('the password should contain at least 1 uppercase letter')
        break
    elif not re.search('[0-9]', password):
        flag = -1
        print('the password should contain at least 1 digit')
        break
    elif not re.search('[_.]', password):
        flag = -1
        print('the password should contain either "_" or "."')
        break
    else:
        flag = 0
        print('Good job! The password is valid')
        break
