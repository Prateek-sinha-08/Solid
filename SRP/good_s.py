from dataclasses import dataclass
from abc import ABC, abstractmethod

@dataclass
class OrderItem:
    name: str
    price: float
    quantity: int

@dataclass
class Order:
    order_id: int
    items: list[OrderItem]
    total: float

class Database(ABC):
    @abstractmethod
    def save(self, order: Order):
        pass

class NotificationService(ABC):
    @abstractmethod
    def send_notification(self, order_id: int):
        pass

class PostgresDB(Database):
    def save(self, order: Order):
        # Logic to save the order to the database
        print(f"Order {order.order_id} saved to PostgresDB.")

class MailService(NotificationService):
    def send_notification(self, order_id: int):
        # Logic to send a notification
        print(f"Notification sent for order {order_id}.")

class OrderService:
    def __init__(self, db: Database, notification_service: NotificationService):
        self.db = db
        self.notification_service = notification_service

    def calculate_total(self, items: list[OrderItem]) -> float:
        # logic to cal the total of orders
        total = sum(item.price * item.quantity for item in items)
        print(f"Total calculated: {total}")
        return total

    def create_order(self, order_id: int, items: list[OrderItem]):
        total = self.calculate_total(items)
        order = Order(order_id=order_id, items=items, total=total)
        self.db.save(order)
        self.notification_service.send_notification(order_id)


# Example usage
db = PostgresDB()
notification_service = MailService()
order_service = OrderService(db, notification_service)
order_items = [OrderItem(name="Lays", price=10.0, quantity=2), OrderItem(name="Atta Maggie", price=5.0, quantity=1)]
order_service.create_order(order_id=1, items=order_items)
