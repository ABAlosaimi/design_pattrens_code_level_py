# Backend service
class DataService:
    def fetch(self):
        return "data from DB"

# Decorator adds logging
class LoggingDecorator:
    def __init__(self, service):
        self.service = service

    def fetch(self):
        print("[LOG] Fetching data...")
        return self.service.fetch()

# Usage
service = DataService()
logged_service = LoggingDecorator(service)
print(logged_service.fetch())

#  Python decorators are functions or
#  classes that modify the behavior of other functions or methods at runtime.

# Use cases: logging, access control, caching, or modifying the output of a function without changing its code.
# They allow you to add functionality to existing code in a clean and reusable way.