class Animal:
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return "Woof! 🐶"

class Cat(Animal):
    def speak(self):
        return "Meow! 🐱"
# above we use the interfacing way where each animal class implements the speak method 

# and then when we want to create an animal, we can use a factory function that 
# returns the appropriate class instance based on the input type, thus we abstract 
# the creation logic by only passing the type of animal we want to create
def animal_factory(animal_type):
    factories = {"dog": Dog, "cat": Cat}
    return factories.get(animal_type, Animal)()

pet = animal_factory("dog")
print(pet.speak())  # Output: Woof! 🐶 

# use cases: when the object creation logic is complex or involves multiple conditions,
# or when you want to encapsulate the creation logic in a single place, such as in. 