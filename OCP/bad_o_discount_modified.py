"""if tmrow
1. a student come = 20%
2. black firday sale = 30%
3. first order $200 off
4. premium offer = 25% on orders above 5000

now you will modiffy the DiscountCalculator class to implement 
the above discount offers. VOILATE THE OCP
"""

class DiscountCalculator:

    def calculate(
        self,
        customer_type,
        amount,
        is_student=False,
        is_black_friday=False,
        is_first_order=False,
        is_festival=False
    ):
        if is_student:
            return amount * 0.20
        elif is_black_friday:
            return amount * 0.30

        elif is_first_order:
            return 200

        elif customer_type == "premium" and is_festival:
            return amount * 0.25

        elif customer_type == "regular":
            return amount * 0.05

        elif customer_type == "premium":
            return amount * 0.10

        elif customer_type == "vip":
            return amount * 0.20