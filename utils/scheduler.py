from datetime import datetime, timedelta
from typing import List
from app.models.alert import Alert
from app.services.notification_service import NotificationService
from app.services.user_preference_service import UserPreferenceService
from app.models.user import User

class Scheduler:
    """
    A cron-like scheduler to manage recurring alert reminders.
    This class simulates the reminder logic without an actual background process.
    """
    def __init__(self, notification_service: NotificationService, user_preference_service: UserPreferenceService, users: List[User]):
        self.notification_service = notification_service
        self.user_preference_service = user_preference_service
        self.users = users
        self._last_run = datetime.now()

    def run_reminders(self, interval_hours: int = 2):
        """
        Simulates running the reminder check.
        It checks for new reminders every 'interval_hours' since the last run.
        """
        now = datetime.now()
        if (now - self._last_run).total_seconds() / 3600 >= interval_hours:
            print("--- Running scheduled reminder check ---")
            self._process_reminders()
            self._last_run = now
            print("--- Reminder check complete ---")

    def _process_reminders(self):
        """
        Iterates through all alerts and users to send reminders.
        """
        # Iterate through alerts managed by the NotificationService's AlertService
        for alert in self.notification_service.alert_service._alerts.values():
            if not alert.reminder_enabled or (alert.expiry_time and alert.expiry_time < datetime.now()):
                continue
                
            for user in self.users:
                # Check if the alert is visible to the user
                if self.notification_service.alert_service._is_alert_visible_to_user(alert, user):
                    preference = self.user_preference_service.get_preference(user.user_id, alert.alert_id)
                    
                    # Do not send if already read or snoozed for the day
                    if not preference.read and not preference.is_snoozed_today():
                        self.notification_service.send_notification(alert, user)