class PaymentService:
    def pay(self, payment_type, amount):
        if payment_type == "credit_card":
            print(f"Paid ₹{amount} using credit card")

        elif payment_type == "upi":
            print(f"Paid ₹{amount} using UPI")

        elif payment_type == "paypal":
            print(f"Paid ₹{amount} using PayPal")


"""
If tomorrow we need another payment type, we need to add another if-else block in the pay method.
This violates the Open-Closed Principle because we are modifying the existing code to add new functionality.
If every new variation forces you to repeatedly modify the same stable component, that component is probably a 
candidate for an OCP-oriented extension point.
"""