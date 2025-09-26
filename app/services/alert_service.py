from typing import List, Dict, Optional
from datetime import datetime
from app.models.alert import Alert, Severity
from app.models.user import User

class AlertService:
    def __init__(self):
        self._alerts: Dict[int, Alert] = {}
        self._next_alert_id = 1

    def create_alert(self,
                     title: str,
                     message: str,
                     severity: Severity,
                     visibility: str,
                     target_teams: Optional[List[str]] = None,
                     target_users: Optional[List[int]] = None) -> Alert:
        """
        Creates and stores a new alert with specified properties.
        """
        new_alert = Alert(
            alert_id=self._next_alert_id,
            title=title,
            message=message,
            severity=severity,
            visibility=visibility,
            target_teams=target_teams,
            target_users=target_users
        )
        self._alerts[new_alert.alert_id] = new_alert
        self._next_alert_id += 1
        return new_alert

    def update_alert(self, alert_id: int, **updates) -> Optional[Alert]:
        """Updates an existing alert with new data."""
        alert = self._alerts.get(alert_id)
        if not alert:
            return None
        for key, value in updates.items():
            setattr(alert, key, value)
        return alert

    def get_alerts_for_user(self, user: User) -> List[Alert]:
        """
        Returns a list of alerts relevant to a specific user based on visibility settings.
        """
        relevant_alerts = []
        now = datetime.now()
        for alert in self._alerts.values():
            if alert.expiry_time and alert.expiry_time < now:
                continue
            if self._is_alert_visible_to_user(alert, user):
                relevant_alerts.append(alert)
        return relevant_alerts

    def _is_alert_visible_to_user(self, alert: Alert, user: User) -> bool:
        """
        Helper method to determine if an alert is visible to a user.
        """
        if alert.visibility == "organization":
            return True
        elif alert.visibility == "teams" and user.team in alert.target_teams:
            return True
        elif alert.visibility == "users" and user.user_id in alert.target_users:
            return True
        return False