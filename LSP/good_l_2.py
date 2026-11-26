from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class PromotionPayment(ABC):
    @abstractmethod
    def apply(self, amount):
        pass

class CreditCardPayment(Payment):
    def pay(self, amount):
        print(f"Paying {amount} using Credit Card")


class PayPalPayment(Payment):
    def pay(self, amount):
        print(f"Paying {amount} using PayPal")

class FreePayment(PromotionPayment):
    def apply(self, amount):
        print(f"Applying free payment for {amount}")


def process_payment(payment: Payment, amount):
    payment.pay(amount)

def apply_promotion(promotion: PromotionPayment, amount):
    promotion.apply(amount)

process_payment(CreditCardPayment(), 100)  # Works fine
process_payment(PayPalPayment(), 50)  # Works fine
apply_promotion(FreePayment(), 800)  # Works fine