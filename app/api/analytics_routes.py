from flask import Blueprint, jsonify
from app.services.analytics_service import AnalyticsService
from app.services.alert_service import AlertService
from app.services.user_preference_service import UserPreferenceService

analytics_bp = Blueprint('analytics', __name__, url_prefix='/api/analytics')

# Initialize services (again, use dependency injection in a full app)
alert_service = AlertService()
user_preference_service = UserPreferenceService()
analytics_service = AnalyticsService(alert_service, user_preference_service)

@analytics_bp.route('/metrics', methods=['GET'])
def get_metrics():
    """
    API endpoint to retrieve system-wide analytics.
    """
    metrics = analytics_service.get_alert_metrics()
    return jsonify(metrics)