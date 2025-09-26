from typing import Dict, Optional
from app.models.user_alert_preference import UserAlertPreference
from datetime import date, timedelta

class UserPreferenceService:
    def __init__(self):
        # Key: (user_id, alert_id), Value: UserAlertPreference
        self._preferences: Dict[tuple, UserAlertPreference] = {}

    def get_preference(self, user_id: int, alert_id: int) -> UserAlertPreference:
        """
        Retrieves a user's preference for a specific alert, creating a new one if it doesn't exist.
        """
        key = (user_id, alert_id)
        if key not in self._preferences:
            self._preferences[key] = UserAlertPreference(user_id, alert_id)
        return self._preferences[key]

    def mark_as_read(self, user_id: int, alert_id: int):
        """
        Marks an alert as read for a specific user.
        """
        preference = self.get_preference(user_id, alert_id)
        preference.read = True

    def snooze_alert(self, user_id: int, alert_id: int):
        """
        Snoozes an alert for the current day for a specific user.
        """
        preference = self.get_preference(user_id, alert_id)
        preference.snoozed_until = date.today() + timedelta(days=1)