from abc import ABC, abstractmethod
class Shipment(ABC):
    @abstractmethod
    def ship(self, order_id):
        pass

    def cancel(self, order_id):
        pass

class StandardShipment(Shipment):
    def ship(self, order_id):
        print(f"Shipping order {order_id} using standard shipment method.")

    # def cancel(self, order_id):
    #     print(f"Cancelling order {order_id} using standard shipment method.")

class ExpressShipment(Shipment):
    def ship(self, order_id):
        print(f"Shipping order {order_id} using express shipment method.")

    def cancel(self, order_id):
        raise Exception(f"Express shipment {order_id} cannot be cancelled, only shipped.")

def process_shipment(shipment: Shipment, order_id):
    shipment.cancel(order_id)


process_shipment(StandardShipment(), 123)  # Works fine
process_shipment(ExpressShipment(), 456)  # Works fine
