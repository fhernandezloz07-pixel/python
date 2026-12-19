    # if / else statements: indenting is VERY important, it controls what is part of the if / else statements and the loops
        # if statements
a = True
b = True
c = True
if a: # everything under the if gets printed out assuming a is true
    print('It is true!')
    print('Also print this!')
    if b:
        print('Both are true')
        if c: 
            print('All three are true')
else:
    print('It is false!') # the other condition in case the intial conditions are not true
print('Always print this!') # this is outside of the if and else statements so this will always get printed out!

    # loops - these ware made when the indentation of the if else statements gets comlicated and they start to get long and confusing!!!
        
        # for loop - loops iterate iterables. A list is an example of an iterable
d = [1, 2, 3, 4, 5, 6]
for item in d:
    print(item)

        # while loop - it doesnt iterate items in a list, it just keeps looping until it becomes false
e = 0
while e < 5: 
    print(e)
    e = e + 1    # this line is VERY important, without it, we woul dhave a while loop that prints forever!!!

