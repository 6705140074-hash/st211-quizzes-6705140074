from unittest.mock import patch
from notifications import notify_user


def test_notification_without_real_email():
    with patch("notifications.send_email") as mock_email:
        mock_email.return_value = True

        result = notify_user("student@example.com")

        assert result == "Notified student@example.com"
        mock_email.assert_called_once_with(
            "student@example.com", "Welcome!"
        )