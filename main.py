from flask import Flask
from app.api.admin_routes import admin_bp
from app.api.user_routes import user_bp
from app.api.analytics_routes import analytics_bp
from app.delivery.in_app_delivery import InAppDelivery
from app.services.alert_service import AlertService
from app.services.notification_service import NotificationService
from app.services.user_preference_service import UserPreferenceService
from utils.scheduler import Scheduler
from seed import seed_data

# Initialize Flask app
app = Flask(__name__)

# Register Blueprints for API routes
app.register_blueprint(admin_bp)
app.register_blueprint(user_bp)
app.register_blueprint(analytics_bp)

# Initialize core services
alert_service = AlertService()
user_preference_service = UserPreferenceService()
delivery_strategies = {
    "In-App": InAppDelivery()
}
notification_service = NotificationService(delivery_strategies)

# Seed initial data for testing
users, teams = seed_data(alert_service, user_preference_service)

# Initialize the scheduler
scheduler = Scheduler(notification_service, user_preference_service, users)

if __name__ == '__main__':
    # You can manually trigger the scheduler for demonstration
    # In a real application, this would be a separate background process
    scheduler.run_reminders()

    # Run the Flask app
    app.run(debug=True)