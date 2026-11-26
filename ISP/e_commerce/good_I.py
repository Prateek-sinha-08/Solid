from abc import ABC, abstractmethod

class PaymentChargeService(ABC):
    @abstractmethod
    def charge(self, amount):
        pass

class PaymentRefundService(ABC):
    @abstractmethod
    def refund(self):
        pass

class PaymentCancelService(ABC):
    @abstractmethod
    def cancel(self):
        pass
class PaymentInvoiceService(ABC):
    @abstractmethod
    def invoice(self):
        pass

class StripePayment(PaymentChargeService, PaymentRefundService, PaymentCancelService, PaymentInvoiceService):
    def charge(self, amount):
        print("Charging ${} via Stripe.".format(amount))

    def refund(self):
        print("Refunding via Stripe.")

    def cancel(self):
        print("Cancelling payment via Stripe.")

    def invoice(self):
        print("Generating invoice via Stripe.")


class OrderService:
    def __init__(self, payment_charge_service: PaymentChargeService):
        self.payment_charge_service = payment_charge_service

    def process_payment(self, amount):
        self.payment_charge_service.charge(amount)

