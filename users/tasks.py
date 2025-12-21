from celery import shared_task
from django.core.mail import send_mail
import time

@shared_task
def send_welcome_email_task(user_email, username):
    # Simulate a time-consuming email sending process
    print(f"Preparing to send welcome email to {username} ({user_email})...")
    time.sleep(5) # Simulate delay
    # In a real app, you would configure SMTP and use send_mail
    # send_mail(
    #     'Welcome to HR System',
    #     f'Hi {username}, welcome to the team!',
    #     'noreply@hrsystem.com',
    #     [user_email],
    #     fail_silently=False,
    # )
    print(f"Welcome email sent to {user_email}!")
    return "Email Sent"
