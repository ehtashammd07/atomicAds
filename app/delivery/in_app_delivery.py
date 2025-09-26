from app.delivery.delivery_strategy import DeliveryStrategy
from app.models.alert import Alert
from app.models.user import User

class InAppDelivery(DeliveryStrategy):
    """
    Concrete strategy for delivering in-app notifications.
    """
    def send(self, alert: Alert, user: User):
        print(f"Sending In-App notification to user {user.name} (ID: {user.user_id}):")
        print(f"  Title: {alert.title}")
        print(f"  Message: {alert.message}")