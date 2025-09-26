from typing import List, Dict
from app.models.alert import Alert
from app.models.user import User
from app.models.notification_log import NotificationLog
from app.delivery.delivery_strategy import DeliveryStrategy
from datetime import datetime

class NotificationService:
    def __init__(self, delivery_strategies: Dict[str, DeliveryStrategy]):
        self.delivery_strategies = delivery_strategies
        self._notification_log: List[NotificationLog] = []
        self._next_log_id = 1

    def send_notification(self, alert: Alert, user: User):
        """
        Sends an alert to a user using the appropriate delivery channel.
        """
        strategy = self.delivery_strategies.get(alert.delivery_type)
        if strategy:
            strategy.send(alert, user)
            self._log_delivery(alert, user)
        else:
            print(f"No delivery strategy found for type: {alert.delivery_type}")

    def _log_delivery(self, alert: Alert, user: User):
        """
        Logs a successful notification delivery.
        """
        log_entry = NotificationLog(
            log_id=self._next_log_id,
            alert_id=alert.alert_id,
            user_id=user.user_id,
            timestamp=datetime.now()
        )
        self._notification_log.append(log_entry)
        self._next_log_id += 1