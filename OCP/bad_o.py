class PaymentService:
    def pay(self, payment_type, amount):
        if payment_type == "credit_card":
            print(f"Paid ₹{amount} using credit card")

        elif payment_type == "upi":
            print(f"Paid ₹{amount} using UPI")

        elif payment_type == "paypal":
            print(f"Paid ₹{amount} using PayPal")