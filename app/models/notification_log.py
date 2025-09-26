from datetime import datetime

class NotificationLog:
    """
    Logs each instance of an alert being delivered to a user.
    """
    def __init__(self, log_id: int, alert_id: int, user_id: int, timestamp: datetime):
        self.log_id = log_id
        self.alert_id = alert_id
        self.user_id = user_id
        self.timestamp = timestamp

    def __repr__(self):
        return f"NotificationLog(id={self.log_id}, alert_id={self.alert_id}, user_id={self.user_id}, timestamp='{self.timestamp}')"