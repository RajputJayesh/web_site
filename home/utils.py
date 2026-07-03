from threading import Thread
from django.core.mail import send_mail
from django.conf import settings

# Admin

def _send_email(subject, message, recipient_list):
    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=recipient_list,
            fail_silently=False,
        )
    except Exception as e:
        print("Email Error:", e)

# Admin

def send_email(subject, message, recipient_list):
    Thread(
        target=_send_email,
        args=(subject, message, recipient_list),
        daemon=True,
    ).start()