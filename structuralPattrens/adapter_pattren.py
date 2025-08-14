# Legacy system
class OldPaymentGateway:
    def send_payment(self, amount):
        print(f"Processing payment of ${amount} through OldPaymentGateway")

# New interface expected by backend
class PaymentProcessor:
    def pay(self, amount):
        pass

# Adapter
class PaymentAdapter(PaymentProcessor):
    def __init__(self, old_gateway):
        self.old_gateway = old_gateway

    def pay(self, amount):
        self.old_gateway.send_payment(amount) # here we adapt the old interface to the new one 

# Usage
old_gateway = OldPaymentGateway()
adapter = PaymentAdapter(old_gateway)
adapter.pay(100)  # Adapts the old interface to the new one

# use cases: integrating legacy systems with new systems, adapting incompatible interfaces,
# or when you want to provide a consistent interface for different implementations.