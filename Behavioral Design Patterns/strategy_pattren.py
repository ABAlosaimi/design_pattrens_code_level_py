class Strategy:
    def execute(self):
        pass

class FastStrategy(Strategy): # way num 1 of doing the startegy xyz 
    def execute(self):
        return "Executing fast strategy! ⚡"

class SlowStrategy(Strategy): # way num 2 of doing the startegy xyz
    def execute(self):
        return "Executing slow strategy... 🐢"

class Context: # the class that receives the way number you want from the strategy xyz 
    def __init__(self, strategy):
        self.strategy = strategy
    
    def execute_strategy(self):
        return self.strategy.execute()

context = Context(FastStrategy())
print(context.execute_strategy())  # Executing fast strategy! ⚡

context.strategy = SlowStrategy()
print(context.execute_strategy())  # Executing slow strategy... 🐢

# Use cases: when you have multiple algorithms for a specific task and want to switch between them dynamically,
# or when you want to encapsulate the behavior of an object and allow it to change its behavior at runtime.
# Examples include sorting algorithms, compression methods, or any scenario where the algorithm can vary based on the context.