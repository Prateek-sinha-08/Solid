from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class CreditCardPayment(Payment):
    def pay(self, amount):
        print(f"Paying {amount} using Credit Card")

class PayPalPayment(Payment):
    def pay(self, amount):
        print(f"Paying {amount} using PayPal")

class FreePayment(Payment):
    def pay(self, amount):
        raise Exception("Only free payments are allowed, cannot pay with this method.")

def process_payment(payment: Payment, amount):
    payment.pay(amount)

process_payment(CreditCardPayment(), 100)  # Works fine
process_payment(PayPalPayment(), 50)  # Works fine
process_payment(FreePayment(), 0)  # Raises Exception, violates LSP