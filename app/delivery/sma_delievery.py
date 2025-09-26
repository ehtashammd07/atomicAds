from app.delivery.delivery_strategy import DeliveryStrategy
from app.models.alert import Alert
from app.models.user import User

class SMSDelivery(DeliveryStrategy):
    """
    Placeholder for a future SMS notification strategy.
    """
    def send(self, alert: Alert, user: User):
        print(f"Simulating sending an SMS to {user.name} (ID: {user.user_id}):")
        print(f"  Message: {alert.title} - {alert.message}")
        # In a real implementation, this would use an SMS API like Twilio or Vonage.