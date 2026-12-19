# operators perform operations on variables and values. 
# Variables are the data, operators are what to do with that data.

    # Arithmetic Operators
# addition
print(6 + 9) 
# multiplication
print(6 * 9)
# power
print(6 ** 9)
# division - will always give a float value back
print(6 / 9) 
# modulus - gives the remainder after every division
print(20 % 6)

    # arithmetic operators with strings
# addition - this only works with strings, no numbers
print('string 1 ' + 'string 2')
    # print('string 1 ' + 2) this does NOT work
# multiplication - this works only with a string and the number of times you want to multiply it
print('string 1 ' * 4)

    #Comparison operators, logical operators, membership operators - these operators all evalueate 2 variables and produce true or false
    # Comparison operators
print(True == True)
print(4 < 5)
print(5 <= 5)
print(5 > 2)
print(5 >= 2)
    # logical operators (the three types: and, or, not) -> both have to be true, at leas one has to be true, not flips to the opposite thing!
print(True and True)
print(True and False)
print(True or False)
print(False or False)
print(not True)
print(not False)

    # membership operators(the two types: in, not in)
print(1 in [1, 2, 3, 4, 5])
print(10 in [1, 2, 3, 4, 5])
print('cat' in 'my pet cat')
print('cat' not in 'catatonic')


