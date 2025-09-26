from datetime import datetime
from enum import Enum
from typing import List, Optional

class Severity(Enum):
    """
    Defines the severity levels for an alert.
    """
    INFO = "Info"
    WARNING = "Warning"
    CRITICAL = "Critical"

class Alert:
    """
    Represents an alert in the system.
    """
    def __init__(self,
                 alert_id: int,
                 title: str,
                 message: str,
                 severity: Severity,
                 delivery_type: str = "In-App",
                 visibility: str = "organization",
                 target_teams: Optional[List[str]] = None,
                 target_users: Optional[List[int]] = None,
                 start_time: Optional[datetime] = None,
                 expiry_time: Optional[datetime] = None,
                 reminder_enabled: bool = True):
        self.alert_id = alert_id
        self.title = title
        self.message = message
        self.severity = severity
        self.delivery_type = delivery_type
        self.visibility = visibility
        self.target_teams = target_teams if target_teams is not None else []
        self.target_users = target_users if target_users is not None else []
        self.start_time = start_time if start_time else datetime.now()
        self.expiry_time = expiry_time
        self.reminder_enabled = reminder_enabled

    def __repr__(self):
        return f"Alert(id={self.alert_id}, title='{self.title}', severity={self.severity.name})"