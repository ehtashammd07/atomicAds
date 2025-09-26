class Team:
    """
    Represents a team in the organization.
    """
    def __init__(self, team_id: int, name: str):
        self.team_id = team_id
        self.name = name
    
    def __repr__(self):
        return f"Team(id={self.team_id}, name='{self.name}')"