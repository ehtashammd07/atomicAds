import unittest
from app.services.alert_service import AlertService
from app.services.user_preference_service import UserPreferenceService
from app.models.alert import Severity
from app.models.user import User

class TestServices(unittest.TestCase):
    def setUp(self):
        self.alert_service = AlertService()
        self.user_preference_service = UserPreferenceService()
        self.user_org = User(user_id=1, name="Org User", team="Marketing")
        self.user_team = User(user_id=2, name="Team User", team="Engineering")
        self.user_individual = User(user_id=3, name="Solo User", team="Marketing")

    def test_create_alert(self):
        alert = self.alert_service.create_alert(
            title="Outage",
            message="Server is down.",
            severity=Severity.CRITICAL,
            visibility="organization"
        )
        self.assertIsNotNone(alert)
        self.assertEqual(len(self.alert_service._alerts), 1)

    def test_get_alerts_for_user_org_visibility(self):
        self.alert_service.create_alert(
            title="All Hands Meeting",
            message="Meeting at 2 PM.",
            severity=Severity.INFO,
            visibility="organization"
        )
        alerts = self.alert_service.get_alerts_for_user(self.user_org)
        self.assertEqual(len(alerts), 1)

    def test_get_alerts_for_user_team_visibility(self):
        self.alert_service.create_alert(
            title="Eng. Update",
            message="New repo created.",
            severity=Severity.INFO,
            visibility="teams",
            target_teams=["Engineering"]
        )
        alerts = self.alert_service.get_alerts_for_user(self.user_team)
        self.assertEqual(len(alerts), 1)
        alerts_wrong_team = self.alert_service.get_alerts_for_user(self.user_org)
        self.assertEqual(len(alerts_wrong_team), 0)

    def test_get_alerts_for_user_individual_visibility(self):
        self.alert_service.create_alert(
            title="Personal Reminder",
            message="Check-in with manager.",
            severity=Severity.INFO,
            visibility="users",
            target_users=[self.user_individual.user_id]
        )
        alerts = self.alert_service.get_alerts_for_user(self.user_individual)
        self.assertEqual(len(alerts), 1)
        alerts_other_user = self.alert_service.get_alerts_for_user(self.user_org)
        self.assertEqual(len(alerts_other_user), 0)

    def test_mark_as_read(self):
        self.alert_service.create_alert(title="Test", message="", severity=Severity.INFO, visibility="organization")
        self.user_preference_service.mark_as_read(user_id=self.user_org.user_id, alert_id=1)
        pref = self.user_preference_service.get_preference(self.user_org.user_id, 1)
        self.assertTrue(pref.read)

    def test_snooze_alert(self):
        self.alert_service.create_alert(title="Test", message="", severity=Severity.INFO, visibility="organization")
        self.user_preference_service.snooze_alert(user_id=self.user_org.user_id, alert_id=1)
        pref = self.user_preference_service.get_preference(self.user_org.user_id, 1)
        self.assertTrue(pref.is_snoozed_today())

if __name__ == '__main__':
    unittest.main()