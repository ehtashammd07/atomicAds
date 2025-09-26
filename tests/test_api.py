import unittest
from flask import Flask
from app.api.admin_routes import admin_bp, alert_service as admin_service_mock
from app.api.user_routes import user_bp, alert_service as user_service_mock, user_preference_service as user_pref_mock
from app.api.analytics_routes import analytics_bp, alert_service as analytics_service_mock, user_preference_service as analytics_pref_mock

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.app = Flask(__name__)
        self.app.config['TESTING'] = True
        self.app.register_blueprint(admin_bp)
        self.app.register_blueprint(user_bp)
        self.app.register_blueprint(analytics_bp)
        self.client = self.app.test_client()
        self.app.testing = True

        # Clear mock services for each test
        admin_service_mock._alerts.clear()
        user_service_mock._alerts.clear()
        user_pref_mock._preferences.clear()
        analytics_service_mock._alerts.clear()
        analytics_pref_mock._preferences.clear()


    def test_create_alert_api(self):
        response = self.client.post(
            '/api/admin/alerts',
            json={
                "title": "New System",
                "message": "Update your software.",
                "severity": "Info",
                "visibility": "organization"
            }
        )
        self.assertEqual(response.status_code, 201)
        self.assertIn("Alert created successfully", response.json['message'])

    def test_get_user_alerts_api(self):
        # Create an alert via the service mock
        alert_service_mock.create_alert(
            title="User Alert",
            message="This is for the user.",
            severity=Severity.INFO,
            visibility="users",
            target_users=[1]
        )
        
        # Test the user endpoint
        response = self.client.get('/api/user/alerts')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json), 1)
        self.assertEqual(response.json[0]['title'], "User Alert")

    def test_snooze_alert_api(self):
        # Create an alert first
        alert_service_mock.create_alert(
            title="Snooze Test",
            message="Can you snooze this?",
            severity=Severity.INFO,
            visibility="users",
            target_users=[1]
        )
        # Snooze the alert via API
        response = self.client.post('/api/user/alerts/1/snooze')
        self.assertEqual(response.status_code, 200)
        self.assertIn("snoozed for the day", response.json['message'])

        # Verify the snooze status by fetching alerts again
        response = self.client.get('/api/user/alerts')
        self.assertTrue(response.json[0]['is_snoozed_today'])

if __name__ == '__main__':
    unittest.main()