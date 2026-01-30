"""Acronym
a word, that consists of first letters of each word in text
input text
split into the words
uppercase
"""

text = input('enter the phrase: ')
up_text = list(text.upper().split())
acro = []
for each in up_text:
    acro.append(each[0])
print(''.join(acro))