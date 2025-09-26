import unittest
from datetime import datetime, date, timedelta
from app.models.alert import Alert, Severity
from app.models.user import User
from app.models.team import Team
from app.models.user_alert_preference import UserAlertPreference
from app.models.notification_log import NotificationLog

class TestModels(unittest.TestCase):

    def test_alert_creation(self):
        alert = Alert(alert_id=1, title="Test Alert", message="This is a test.", severity=Severity.INFO)
        self.assertEqual(alert.alert_id, 1)
        self.assertEqual(alert.title, "Test Alert")
        self.assertEqual(alert.severity, Severity.INFO)
        self.assertEqual(alert.visibility, "organization")

    def test_user_creation(self):
        user = User(user_id=1, name="John Doe", team="Engineering")
        self.assertEqual(user.user_id, 1)
        self.assertEqual(user.name, "John Doe")
        self.assertEqual(user.team, "Engineering")

    def test_team_creation(self):
        team = Team(team_id=1, name="Marketing")
        self.assertEqual(team.team_id, 1)
        self.assertEqual(team.name, "Marketing")

    def test_user_alert_preference(self):
        pref = UserAlertPreference(user_id=1, alert_id=1)
        self.assertFalse(pref.read)
        self.assertIsNone(pref.snoozed_until)

    def test_user_alert_snooze(self):
        pref = UserAlertPreference(user_id=1, alert_id=1)
        pref.snoozed_until = date.today()
        self.assertTrue(pref.is_snoozed_today())
        
        tomorrow = date.today() + timedelta(days=1)
        pref.snoozed_until = tomorrow
        self.assertTrue(pref.is_snoozed_today())

        yesterday = date.today() - timedelta(days=1)
        pref.snoozed_until = yesterday
        self.assertFalse(pref.is_snoozed_today())

    def test_notification_log_creation(self):
        log = NotificationLog(log_id=1, alert_id=1, user_id=1, timestamp=datetime.now())
        self.assertEqual(log.log_id, 1)
        self.assertEqual(log.alert_id, 1)
        self.assertEqual(log.user_id, 1)

if __name__ == '__main__':
    unittest.main()