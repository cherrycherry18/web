#!/usr/bin/env python3
"""
Quick Email Test for SOCRP
This script tests if email sending is working.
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

def test_email():
    print("=" * 50)
    print("Quick Email Test")
    print("=" * 50)
    print()
    
    # Check configuration
    print("Current Configuration:")
    print(f"Backend: {settings.EMAIL_BACKEND}")
    print(f"Host: {settings.EMAIL_HOST}")
    print(f"User: {settings.EMAIL_HOST_USER}")
    print(f"Password configured: {'Yes' if settings.EMAIL_HOST_PASSWORD and settings.EMAIL_HOST_PASSWORD != 'your-app-password' else 'No'}")
    print()
    
    if settings.EMAIL_HOST_PASSWORD == 'your-app-password':
        print("ERROR: Gmail credentials not configured!")
        print("Run: python setup_gmail.py")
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
        
    except Exception as e:
        print(f"ERROR: Failed to send email: {e}")
        print()
        print("Common issues:")
        print("1. Gmail App Password incorrect")
        print("2. 2-Factor Authentication not enabled")
        print("3. Internet connection problem")
        print("4. Gmail account security settings")

if __name__ == "__main__":
    test_email()
