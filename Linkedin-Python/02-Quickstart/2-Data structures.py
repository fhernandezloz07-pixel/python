    # lists - you can have ANYTHING in a list, we can also know the length of the list, the order does matter!
my_list = ["*&(%!", False, [1, 2, 3], [], 'hello', 9]
print(my_list)
print(len(my_list))

    # sets - almost identical to a list, the key difference is all of the elements have to be unique, the order does not matter. They also have curly brackets!!!
my_set = {1, 2, 3, 4, 5}
print(type(my_set))

my_second_set = {1, 1, 2, 2} # notice how these are not unique, lets see what prints out...
print(my_second_set)
# should print {1, 2} only

# Does order matter, in a list yes, in a set no.
# ex: 
lst1 = [1, 2] 
lst2 = [2, 1] 
print(lst1 == lst2) # prints false

set1 = {1, 2}
set2 = {2, 1}
print(set1 == set2) # prints true

    # tuples - very similar to lists, order matters with tuples as well but I can't append or add things to tuples
my_list.append(4) # this is valid in a list, if i try the append feature on a tuple it doesn't work
print(my_list)

# why would I even use a tuple then? python knows we will never add to them so it is more memory efficient, we will not allocate more memory than needed
# it is thus good for storing a lot of little things like x and y coordinates

    # Dictionary - similar to a real dictionary, you can add words or anything to it and assign them meaning or another value, then when you look that thing up it will spit out whatever you assigned it!
    # keys have to be unique
my_dictionary = {
    'apple' : 'A red fruit',
    'bear' : 'A scary animal'
}
print(my_dictionary['apple']) # this is how you call back a dictionary