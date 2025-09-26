# Atomic Ads: Alerting & Notification Platform

## Project Description
[cite_start]This is a lightweight alerting and notification system designed to help organizations keep their teams informed about important events[cite: 3]. [cite_start]It balances admin configurability with user control while ensuring a clean OOP design, extensibility, and code clarity[cite: 5].

## Features (MVP Scope)
* [cite_start]**Alert Management**: Admins can create unlimited alerts with a title, message, severity, and delivery type[cite: 13, 14, 15, 16, 17, 18, 19]. [cite_start]They can also update or archive existing alerts[cite: 26].
* [cite_start]**Visibility Control**: Alerts can be configured for the entire organization, specific teams, or individual users[cite: 23, 24, 25].
* [cite_start]**In-App Delivery**: Notifications are delivered in-app[cite: 57]. [cite_start]The system is future-proof for additional channels like Email and SMS[cite: 19, 71].
* [cite_start]**Reminder Logic**: Alerts re-trigger every 2 hours until the user explicitly snoozes it for the day or the alert expires[cite: 20, 38, 40, 41]. [cite_start]The snooze resets the next day if the alert is still active[cite: 43].
* [cite_start]**User Control**: End users receive relevant alerts and can snooze them for the current day[cite: 37, 42]. [cite_start]They can also mark alerts as read/unread[cite: 46].
* [cite_start]**Analytics Dashboard**: The system shows metrics like total alerts created, alerts delivered vs. read, and snoozed counts per alert[cite: 51, 52, 53].

## Getting Started

### Prerequisites
* Python 3.8+
* pip

### Setup
1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd atomic_ads
    ```
2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    # On macOS/Linux
    source venv/bin/activate
    # On Windows
    venv\Scripts\activate
    ```
3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

### Running the Application
1.  **Start the server:**
    ```bash
    python main.py
    ```
    The application will run on `http://127.0.0.1:5000`.

### API Endpoints

#### Admin APIs
* [cite_start]`POST /api/admin/alerts`: Create a new alert[cite: 96].
* [cite_start]`PUT /api/admin/alerts/<id>`: Update an existing alert[cite: 96].
* [cite_start]`GET /api/admin/alerts`: List all created alerts[cite: 96].

#### User APIs
* [cite_start]`GET /api/user/alerts`: Fetch alerts relevant to the user[cite: 97].
* [cite_start]`POST /api/user/alerts/<id>/read`: Mark an alert as read[cite: 97].
* [cite_start]`POST /api/user/alerts/<id>/snooze`: Snooze an alert for the day[cite: 97].

#### Analytics API
* [cite_start]`GET /api/analytics/metrics`: Get system-wide analytics data[cite: 99].

## Extensibility
The codebase is designed with key OOP principles to allow for easy expansion:
* [cite_start]**Strategy Pattern** for new notification channels (e.g., Email, SMS)[cite: 81].
* [cite_start]**Observer Pattern** for user subscription to alerts[cite: 82].
* [cite_start]**State Pattern** for snooze/read/unread logic[cite: 83].

## Testing
To run the unit tests, use the following command:
```bash
python -m unittest discover tests