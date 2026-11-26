from abc import ABC, abstractmethod

class NotificationService(ABC):

    @abstractmethod
    def send(self, message: str) -> None:
        """Send the notification."""
        pass


class EmailNotification(NotificationService):

    def send(self, message: str) -> None:
        print(f"Email sent: {message}")

class DisabledNotification(NotificationService):

    def send(self, message: str) -> None:
        raise RuntimeError(
            "Notifications are disabled"
        )

def notify_users(
    service: NotificationService,
    message: str
):
    service.send(message)

notify_users(EmailNotification(), "Hello, this is a notification!")  # Works fine
notify_users(DisabledNotification(), "This will raise an exception")  # Raises RuntimeError, violates LSP