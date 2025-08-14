class Singleton:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance # here when we have already created an instance,
                             # we return the same instance adress, which poniting to the same object in the heap 

# Yes, in Python, all classes implicitly inherit from the built-in object class unless you specify another superclass.
# When you call super().__new__(cls), you are invoking the __new__ method of the superclass, which is usually object.
# This method is responsible for actually creating a new instance in memory.

obj1 = Singleton()
obj2 = Singleton()
print(obj1 is obj2) # true 

# use cases: logging, configuration management, database connections, etc.