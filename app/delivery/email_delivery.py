from app.delivery.delivery_strategy import DeliveryStrategy
from app.models.alert import Alert
from app.models.user import User

class EmailDelivery(DeliveryStrategy):
    """
    Placeholder for a future email notification strategy.
    """
    def send(self, alert: Alert, user: User):
        print(f"Simulating sending an Email to {user.name} (ID: {user.user_id}):")
        print(f"  Subject: {alert.title}")
        print(f"  Body: {alert.message}")
        # In a real implementation, this would use an email library like smtplib or a service API.