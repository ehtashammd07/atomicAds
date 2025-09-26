from flask import Blueprint, request, jsonify
from app.services.alert_service import AlertService
from app.services.user_preference_service import UserPreferenceService
from app.models.user import User

user_bp = Blueprint('user', __name__, url_prefix='/api/user')
# In a real app, these services would be dependency-injected.
alert_service = AlertService() 
user_preference_service = UserPreferenceService()

# This is a mock user for demonstration purposes. In a real application, user data would come from authentication.
MOCK_USER = User(user_id=1, name="John Doe", team="Engineering")

@user_bp.route('/alerts', methods=['GET'])
def get_user_alerts():
    """
    API endpoint for an End User to fetch their relevant alerts.
    """
    relevant_alerts = alert_service.get_alerts_for_user(MOCK_USER)
    
    alert_list = []
    for alert in relevant_alerts:
        preference = user_preference_service.get_preference(MOCK_USER.user_id, alert.alert_id)
        alert_data = {
            "id": alert.alert_id,
            "title": alert.title,
            "message": alert.message,
            "severity": alert.severity.value,
            "is_read": preference.read,
            "is_snoozed_today": preference.is_snoozed_today()
        }
        alert_list.append(alert_data)
        
    return jsonify(alert_list)

@user_bp.route('/alerts/<int:alert_id>/read', methods=['POST'])
def mark_alert_read(alert_id):
    """
    API endpoint to mark an alert as read.
    """
    user_preference_service.mark_as_read(MOCK_USER.user_id, alert_id)
    return jsonify({"message": f"Alert {alert_id} marked as read."})

@user_bp.route('/alerts/<int:alert_id>/snooze', methods=['POST'])
def snooze_alert(alert_id):
    """
    API endpoint to snooze an alert for the day.
    """
    user_preference_service.snooze_alert(MOCK_USER.user_id, alert_id)
    return jsonify({"message": f"Alert {alert_id} snoozed for the day."})