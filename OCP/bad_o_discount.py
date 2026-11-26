class DiscountCalculator:
    def calculate(self, c_type: str, amt: float) -> float:
        if c_type == "regular":
            return amt * 0.05 #5%discount

        elif c_type == "premium":
            return amt * 0.10 #10%discount

        elif c_type == "vip":
            return amt * 0.15 #15%discount


discount = DiscountCalculator().calculate("regular", 100)
print(f"Discount for regular customer: {discount}")