from typing import Optional

class User:
    """
    Represents a user in the system.
    """
    def __init__(self, user_id: int, name: str, team: Optional[str] = None):
        self.user_id = user_id
        self.name = name
        self.team = team

    def __repr__(self):
        return f"User(id={self.user_id}, name='{self.name}', team='{self.team}')"