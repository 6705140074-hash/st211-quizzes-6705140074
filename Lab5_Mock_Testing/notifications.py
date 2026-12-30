def send_email(to, subject):
    raise NotImplementedError("Email service unavailable in tests")


def notify_user(user_email):
    send_email(user_email, "Welcome!")
    return f"Notified {user_email}"