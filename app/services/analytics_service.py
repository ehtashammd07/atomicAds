from typing import Dict
from app.services.alert_service import AlertService
from app.services.user_preference_service import UserPreferenceService
from app.models.alert import Severity

class AnalyticsService:
    def __init__(self, alert_service: AlertService, user_preference_service: UserPreferenceService):
        self.alert_service = alert_service
        self.user_preference_service = user_preference_service

    def get_alert_metrics(self) -> Dict:
        """
        Provides system-wide metrics on alerts.
        """
        total_alerts = len(self.alert_service._alerts)
        snoozed_counts = {}
        severity_breakdown = {s.value: 0 for s in Severity}

        for alert in self.alert_service._alerts.values():
            snoozed_count = sum(
                1 for pref in self.user_preference_service._preferences.values()
                if pref.alert_id == alert.alert_id and pref.is_snoozed_today()
            )
            snoozed_counts[alert.alert_id] = snoozed_count
            severity_breakdown[alert.severity.value] += 1

        return {
            "total_alerts_created": total_alerts,
            "snoozed_counts_per_alert": snoozed_counts,
            "breakdown_by_severity": severity_breakdown,
        }