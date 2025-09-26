from typing import List, Tuple
from app.models.user import User
from app.models.team import Team
from app.models.alert import Severity
from app.services.alert_service import AlertService
from app.services.user_preference_service import UserPreferenceService

def seed_data(alert_service: AlertService, user_preference_service: UserPreferenceService) -> Tuple[List[User], List[Team]]:
    """
    Seeds the application with predefined users, teams, and alerts for testing.
    Returns the seeded users and teams.
    """
    print("Seeding initial data...")
    
    # Predefined users and teams
    users = [
        User(user_id=1, name="Admin User", team="IT"),
        User(user_id=2, name="John Smith", team="Engineering"),
        User(user_id=3, name="Jane Doe", team="Marketing"),
        User(user_id=4, name="Peter Jones", team="Engineering")
    ]
    teams = [
        Team(team_id=1, name="IT"),
        Team(team_id=2, name="Engineering"),
        Team(team_id=3, name="Marketing")
    ]

    # Predefined alerts
    alert_service.create_alert(
        title="Server Maintenance",
        message="Scheduled server maintenance tonight from 10 PM to 12 AM.",
        severity=Severity.WARNING,
        visibility="organization"
    )

    alert_service.create_alert(
        title="Q3 Marketing Budget",
        message="The Q3 marketing budget has been finalized and approved.",
        severity=Severity.INFO,
        visibility="teams",
        target_teams=["Marketing"]
    )
    
    alert_service.create_alert(
        title="Urgent Bug Fix",
        message="A critical security bug has been identified. Please address it immediately.",
        severity=Severity.CRITICAL,
        visibility="teams",
        target_teams=["Engineering"]
    )
    
    # Simulating a user snoozing an alert for testing
    user_preference_service.snooze_alert(user_id=3, alert_id=2)
    
    print("Seeding complete.")
    return users, teams