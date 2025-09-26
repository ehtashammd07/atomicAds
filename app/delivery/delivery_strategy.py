from abc import ABC, abstractmethod
from app.models.alert import Alert
from app.models.user import User

class DeliveryStrategy(ABC):
    """
    Abstract base class for notification delivery channels.
    """
    @abstractmethod
    def send(self, alert: Alert, user: User):
        pass