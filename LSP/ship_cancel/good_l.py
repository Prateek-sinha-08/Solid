from abc import ABC, abstractmethod

class CreateShipment(ABC):
    @abstractmethod
    def create(self, order_id):
        pass

class CancelShipment(ABC):
    @abstractmethod
    def cancel(self, order_id):
        pass

class StandardShipment(CreateShipment, CancelShipment):
    def create(self, order_id):
        print(f"Creating standard shipment for order {order_id}.")

    def cancel(self, order_id):
        print(f"Cancelling standard shipment for order {order_id}.")

class ExpressShipment(CreateShipment):
    def create(self, order_id):
        print(f"Creating express shipment for order {order_id}.")

    # ExpressShipment does not implement cancel, as it cannot be cancelled.

def process_shipment(shipment: CreateShipment, order_id):
    shipment.create(order_id)

def cancel_shipment(shipment: CancelShipment, order_id):
    shipment.cancel(order_id)

process_shipment(StandardShipment(), 123)  # Works fine
process_shipment(ExpressShipment(), 456)  # Works fine

cancel_shipment(StandardShipment(), 123)  # Works fine
# cancel_shipment(ExpressShipment(), 456)  # This will raise an error