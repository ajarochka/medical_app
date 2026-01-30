"""A series of different parts of sentences come together randomly with new interesting sentences.
What will be used: random, integer, print, strings, breaks, functions, for, range"""

line = 'first;second;third'
thing = line.split()
print(thing)            # ['first;second;third']
print(len(thing))       # 1
thing = line.split(';')
print(thing)            # ['first', 'second', 'third']
print(len(thing))       # 3