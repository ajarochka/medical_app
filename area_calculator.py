"""The user will be prompted with a shape-selecting menu.
Then the user will give the appropriate information needed to solve for the area, and the
computer will give the field.
What will be used: input/output, integer, variables, strings, print, if/elif/else"""

def area(shape, r, height):
    pi = 3.14159265
    if shape == 'circle':
        area = pi * (r ** 2)
        return int(area)
    elif shape == 'square':
        area = r ** 2
        return int(area)
    elif shape == 'triangle':
        area = 1/2 * r * height
        return int(area)
    elif shape == 'rectangle':
        area = r * height
        return int(area)

print(area('circle', 4, 0))
print(area('square', 4, 0))
print(area('triangle', 4, 5))
print(area('rectangle', 4, 5))
