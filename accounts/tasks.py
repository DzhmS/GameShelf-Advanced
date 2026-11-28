from celery import shared_task
from django.conf import settings
from django.core.mail import send_mail


@shared_task
def test_celery_task():
    return "Celery works!"

@shared_task
def send_welcome_email_task(email):
    send_mail(
        subject="Welcome to GameShelf!",
        message="Thank you for joining GameShelf!",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[email],
        fail_silently=False,
    )
