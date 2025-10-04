#!/usr/bin/env python3
"""
Email Test Script for SOCRP
This script tests if email sending is working correctly.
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

def test_email_sending():
    print("=" * 60)
    print("📧 Testing Email Configuration")
    print("=" * 60)
    print()
    
    # Check current settings
    print("Current Email Settings:")
    print(f"Backend: {settings.EMAIL_BACKEND}")
    print(f"Host: {settings.EMAIL_HOST}")
    print(f"Port: {settings.EMAIL_PORT}")
    print(f"TLS: {settings.EMAIL_USE_TLS}")
    print(f"User: {settings.EMAIL_HOST_USER}")
    print(f"Password set: {'Yes' if settings.EMAIL_HOST_PASSWORD and settings.EMAIL_HOST_PASSWORD != 'your-app-password' else 'No'}")
    print()
    
    if settings.EMAIL_BACKEND == "django.core.mail.backends.console.EmailBackend":
        print("⚠️  Currently using console backend - emails will be printed to console")
        print("To send real emails, update EMAIL_HOST_USER and EMAIL_HOST_PASSWORD in settings.py")
        print()
    
    # Test email
    test_email = input("Enter your email address to test: ").strip()
    
    if not test_email:
        print("❌ Email address is required for testing!")
        return
    
    try:
        print("Sending test email...")
        send_mail(
            'SOCRP Email Test',
            'This is a test email from SOCRP. If you receive this, email configuration is working correctly!',
            settings.DEFAULT_FROM_EMAIL,
            [test_email],
            fail_silently=False,
        )
        print("✅ Test email sent successfully!")
        print(f"Check your inbox at: {test_email}")
        
    except Exception as e:
        print(f"❌ Failed to send test email: {e}")
        print()
        print("Common issues:")
        print("1. Gmail credentials not set correctly")
        print("2. 2-Factor Authentication not enabled")
        print("3. App Password not generated correctly")
        print("4. Internet connection issues")

if __name__ == "__main__":
    test_email_sending()

