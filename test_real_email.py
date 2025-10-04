#!/usr/bin/env python3
"""
Test Real Email Delivery
This script tests if real emails are being sent to inboxes.
"""

import os
import sys
import django

# Add the backend directory to Python path
sys.path.append('backend')

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socrp_backend.settings')
django.setup()

from django.core.mail import send_mail
from django.conf import settings

def test_real_email():
    print("=" * 50)
    print("Test Real Email Delivery")
    print("=" * 50)
    print()
    
    # Check configuration
    print("Current Configuration:")
    print(f"Backend: {settings.EMAIL_BACKEND}")
    print(f"Host: {getattr(settings, 'EMAIL_HOST', 'Not set')}")
    print(f"User: {getattr(settings, 'EMAIL_HOST_USER', 'Not set')}")
    print(f"Password configured: {'Yes' if getattr(settings, 'EMAIL_HOST_PASSWORD', '') and getattr(settings, 'EMAIL_HOST_PASSWORD', '') != 'your-app-password' else 'No'}")
    print()
    
    if settings.EMAIL_BACKEND == "django.core.mail.backends.console.EmailBackend":
        print("WARNING: Still using console backend!")
        print("Run: python setup_real_email.py")
        return
    
    if not getattr(settings, 'EMAIL_HOST_PASSWORD', '') or getattr(settings, 'EMAIL_HOST_PASSWORD', '') == 'your-app-password':
        print("WARNING: Gmail credentials not configured!")
        print("Run: python setup_real_email.py")
        return
    
    # Get test email
    test_email = input("Enter your email to test: ").strip()
    if not test_email:
        print("No email provided. Exiting.")
        return
    
    try:
        print("Sending test email...")
        send_mail(
            'SOCRP Test Email',
            'This is a test email from SOCRP. If you receive this, email is working!',
            settings.DEFAULT_FROM_EMAIL,
            [test_email],
            fail_silently=False,
        )
        print("SUCCESS: Test email sent!")
        print(f"Check your inbox: {test_email}")
        print()
        print("If you don't receive the email:")
        print("1. Check spam folder")
        print("2. Verify Gmail App Password is correct")
        print("3. Make sure 2-Factor Authentication is enabled")
        
    except Exception as e:
        print(f"ERROR: Failed to send email: {e}")
        print()
        print("Common issues:")
        print("1. Gmail App Password incorrect")
        print("2. 2-Factor Authentication not enabled")
        print("3. Internet connection problem")
        print("4. Gmail account security settings")

if __name__ == "__main__":
    test_real_email()
