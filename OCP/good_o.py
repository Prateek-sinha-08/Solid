from abc import ABC, abstractmethod
class DiscountPolicy(ABC):
    @abstractmethod
    def calculate(self, amount):
        pass

class RegularDiscount(DiscountPolicy):
    def calculate(self, amount):
        return amount * 0.05

class PremiumDiscount(DiscountPolicy):
    def calculate(self, amount):
        return amount * 0.10

class VIPDiscount(DiscountPolicy):
    def calculate(self, amount):
        return amount * 0.20

class StudentDiscount(DiscountPolicy):
    def calculate(self, amount):
        return amount * 0.20    

class BlackFridayDiscount(DiscountPolicy):
    def calculate(self, amount):
        return amount * 0.30

class OrderService:
    def __init__(self, discount_policy: DiscountPolicy):
        self.discount_policy = discount_policy

    def calculate_final_amount(self, amount):
        discount = self.discount_policy.calculate(amount)
        return amount - discount


##this is polymorphism in action, we can change the discount policy without modifying the OrderService class

# discount_policy = StudentDiscount()  # You can change this to any discount policy
discount_policy = BlackFridayDiscount()  # You can change this to any discount policy
order_service = OrderService(discount_policy)

amount = 1000

final_amount = order_service.calculate_final_amount(amount)
print(f"Final amount after discount: {final_amount}")
