class Observer: # cloud be any type of class or object that needs to be notified 
    def update(self, message):
        print(f"Received: {message}")

class Subject:
    def __init__(self):
        self._observers = [] # list of observer objects
    
    def attach(self, observer):
        self._observers.append(observer)
    
    def notify(self, message):
        for observer in self._observers:
            observer.update(message)

subject = Subject()
obs1, obs2 = Observer(), Observer()
subject.attach(obs1) # here we added the object to the observer (the middel handler of events) 
subject.attach(obs2)
subject.notify("Data Updated! 🔄") # when an event ocures, we will update the some variables that checkable by the objects so that they know what happened 

# use cases: event handling systems, GUI frameworks, or any system where multiple components need to react to changes in state.