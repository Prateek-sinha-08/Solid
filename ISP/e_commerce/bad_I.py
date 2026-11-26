"""
The problem with this is that even though the code is working fine, the PaymentService interface has too many
methods that are not relevant to the OrderService. The OrderService only needs to charge a payment, but it 
is forced to implement all the other methods as well. This violates the Interface Segregation Principle (ISP), 
which states that clients should not be forced to depend on interfaces they do not use.
"""

from abc import ABC, abstractmethod
class PaymentService(ABC):
    @abstractmethod
    def charge(self, amount):
        pass
    @abstractmethod
    def refund(self):
        pass
    @abstractmethod
    def cancel(self):
        pass
    @abstractmethod
    def invoice(self):
        pass
    @abstractmethod
    def invoice_history(self):
        pass

def StripePayment(PaymentService):
    def charge(self, amount):
        print("Charging ${} via Stripe.".format(amount))

    def refund(self):
        print("Refunding via Stripe.")

    def cancel(self):
        print("Cancelling payment via Stripe.")

    def invoice(self):
        print("Generating invoice via Stripe.")

    def invoice_history(self):
        print("Fetching invoice history via Stripe.")

class OrderService:
    def __init__(self, payment_service: PaymentService):
        self.payment_service = payment_service

    def process_payment(self, amount):
        self.payment_service.charge(amount)

order = OrderService(StripePayment(PaymentService()))
order.process_payment(100)  # Works fine