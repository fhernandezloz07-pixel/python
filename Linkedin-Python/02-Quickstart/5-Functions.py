# print is a function, with function name print!, the argument is hello world!
print('hello world!')

# Rules for functions: 
# 1. Start with a lowrcase def 
# 2. write the name of the function:
# 3. followed by variable names or arguments inside parenthesis
# 4. put a colon and start your block of code
# 5. a return in a function, if needed. -> could be meaningful or arbitrary!!
    
    # if you don't want a return, that may mean you are saving that result for later and you will call it yourself, instead of having the function imediately return it's results when you run your code
        # like the toaster, you either immediately grab the toasted bread, or you can let it be there and collect your bread later!!
        # also like the toaster, a function can work for many different stuff you put into it, or you can modify your function to be able to accomodate for what you want to put in it!

# example with only one variable in our function and a return statement.
def multiplyByThree(val):
    return 3 * val

multiplyByThree(4)

# what if you wan't more than one variable, operator etc. YOU CAN!!
def multiply(val1, val2):
    return val1 * val2

multiply(3, 4)

# None is a special python key world like null or undefined, doesn't have a value, it is of the none type.
    # sometimes you don't put a return on your function
a = [1, 2, 3]
def appendFour(myList):
    myList.append(4)

appendFour(a)
print(a)

print(print('Hello, World!'))