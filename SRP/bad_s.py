class PostgresDB:
    def save(self, o_id):
        # Logic to save the order to the database
        print(f"Order {o_id} saved to PostgresDB.")

class Orderservice:
    def __init__(self, PostgresDB):
        self.db = PostgresDB()

    def create_order(self, order_id):
        # Logic to create an order
        print(f"Order {order_id} created.")

    def store_order(self, order):
        # Logic to store an order
        self.db.save(order)

    def calculate_total(self, o_ids: list):
        # Logic to calculate the total of orders
        total = sum(o_ids)  # Assuming o_ids are numeric for simplicity
        print(f"Total calculated: {total}")
        return total

    def send_notification(self, order_id):
        # Logic to send a notification
        print(f"Notification sent for order {order_id}.")


Os = Orderservice(PostgresDB)
Os.create_order(1)
Os.create_order(2)
Os.store_order(1)
Os.send_notification(1)