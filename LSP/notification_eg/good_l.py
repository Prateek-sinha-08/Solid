from abc import ABC, abstractmethod

class NotificationResult:

    def __init__(
        self,
        success: bool,
        reason: str | None = None
    ):
        self.success = success
        self.reason = reason

class NotificationService(ABC):

    @abstractmethod
    def send(
        self,
        message: str
    ) -> NotificationResult:
        pass

class EmailNotification(NotificationService):

    def send(
        self,
        message: str
    ) -> NotificationResult:

        print(f"Email sent from EmailNotification: {message}")

        return NotificationResult(
            success=True
        )


class DisabledNotification(NotificationService):

    def send(
        self,
        message: str
    ) -> NotificationResult:

        return NotificationResult(
            success=False,
            reason="Notifications are disabled"
        )

def notify_users(
    service: NotificationService,
    message: str
):
    result = service.send(message)

    if result.success:
        print("Notification succeeded")
    else:
        print(
            f"Notification failed: {result.reason}"
        )

notify_users(EmailNotification(), "Hello, this is a notification!")  # Works fine
notify_users(DisabledNotification(), "This will not raise an exception")  # Works fine,


