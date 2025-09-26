from datetime import date
from typing import Optional

class UserAlertPreference:
    """
    Stores user-specific state for an alert (read, unread, snooze).
    """
    def __init__(self, user_id: int, alert_id: int, read: bool = False, snoozed_until: Optional[date] = None):
        self.user_id = user_id
        self.alert_id = alert_id
        self.read = read
        self.snoozed_until = snoozed_until

    def is_snoozed_today(self) -> bool:
        """Checks if the alert is snoozed for the current day."""
        return self.snoozed_until and self.snoozed_until >= date.today()

    def __repr__(self):
        return f"UserAlertPreference(user_id={self.user_id}, alert_id={self.alert_id}, read={self.read}, snoozed_until={self.snoozed_until})"