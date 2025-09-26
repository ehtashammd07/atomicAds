from flask import Blueprint, request, jsonify
from app.services.alert_service import AlertService
from app.models.alert import Severity

admin_bp = Blueprint('admin', __name__, url_prefix='/api/admin')
alert_service = AlertService()

@admin_bp.route('/alerts', methods=['POST'])
def create_alert():
    """
    API endpoint for an Admin to create a new alert.
    """
    data = request.json
    try:
        title = data['title']
        message = data['message']
        severity = Severity(data['severity'])
        visibility = data['visibility']
        target_teams = data.get('target_teams', [])
        target_users = data.get('target_users', [])
        
        new_alert = alert_service.create_alert(
            title=title,
            message=message,
            severity=severity,
            visibility=visibility,
            target_teams=target_teams,
            target_users=target_users
        )
        return jsonify({
            "message": "Alert created successfully.",
            "alert_id": new_alert.alert_id
        }), 201
    except KeyError as e:
        return jsonify({"error": f"Missing required field: {e}"}), 400
    except ValueError:
        return jsonify({"error": "Invalid severity value. Must be 'Info', 'Warning', or 'Critical'."}), 400

@admin_bp.route('/alerts/<int:alert_id>', methods=['PUT'])
def update_alert(alert_id):
    """
    API endpoint to update an existing alert.
    """
    updates = request.json
    updated_alert = alert_service.update_alert(alert_id, **updates)
    if updated_alert:
        return jsonify({"message": "Alert updated successfully."})
    return jsonify({"error": "Alert not found."}), 404

@admin_bp.route('/alerts', methods=['GET'])
def list_alerts():
    """
    API endpoint to list all alerts created by an Admin.
    """
    all_alerts = list(alert_service._alerts.values())
    return jsonify([
        {"id": a.alert_id, "title": a.title, "severity": a.severity.value, "visibility": a.visibility}
        for a in all_alerts
    ])