# what if instead of just the toaster, we want the whole kitchen!!
# what if we want two different kitchens with different abilities and set of appliances? Multiple houses?!

# A class - a oython class is a good way to keep related collections of functions and attributes labeled and organized
    # unlike everything else, classes start with Uppercase!!

# classes usually start with uppercase letters
# everything iside the indent in the class definition
# define and the functions and attributes that a dog has
# special function, the intialization function, this is created whenever the instance of a class dog is created (has 2 underscores on each side) - initialization function
# define a variable called self - the specific instance of the dog class after we have initialized it
# after that we will initialise some attributes and functions
# noticing tht we passes the self variable to the speak function
    # that is why we can use the stuff in the initialization function in other functions
        # we concatenated the dogs name with a string
# lets use our class:
# my_dog is equal to an instance, a newly created instance, of  class Dog
# what if we want to give dogs different names

# my_dog and another_dog are examples of class instances!!!

# think about OOP programing!!!! Part 1
# the spreak function looks like it doesnt have any arguments, there is nothing being passed in these parenthesis
    # but if we look at the function definition in the class it does have one argument, self
# the way python works is that when you have a class instance and you use the dot function syntax, 
    # it acts like your instance was actually passed in as the fist variable of this fucntion
    # so the self variable is literally the first instance of the class that the function was called on 
# part 2
# these class instances are also called objects, Dog objects 
# the variables inside these classes are called attributes, attributes of the objects
# the fucntions inside the class are called methods, we can call them class methods
    # we say that the dog object has the method speak

class Dog: 
    def __init__(self, name): 
        self.name = name # instead of putting a specific name here like 'Rover', we initialized a variable in the init function and used it here
        self.legs = 4

    def speak(self):
        print(self.name + ' says: Bark!')

my_dog = Dog('Rover') 
another_dog = Dog('Fluffy')

my_dog.speak()
another_dog.speak()

