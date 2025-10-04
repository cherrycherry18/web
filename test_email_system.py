#!/usr/bin/env python3
"""
Test Email System for SOCRP
This script tests if the email verification system is working correctly.
"""

import os
import sys
import django

# Add the backend directory to Python path
sys.path.append('backend')

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socrp_backend.settings')
django.setup()

from django.contrib.auth import get_user_model
from accounts.utils import send_verification_email
from django.test import RequestFactory
from django.core.mail import send_mail
from django.conf import settings

def test_email_system():
    print("=" * 60)
    print("Testing SOCRP Email System")
    print("=" * 60)
    print()
    
    # Check current settings
    print("Current Email Configuration:")
    print(f"Backend: {settings.EMAIL_BACKEND}")
    print(f"Host: {settings.EMAIL_HOST}")
    print(f"User: {settings.EMAIL_HOST_USER}")
    print(f"Password configured: {'Yes' if settings.EMAIL_HOST_PASSWORD and settings.EMAIL_HOST_PASSWORD != 'your-app-password' else 'No'}")
    print()
    
    if settings.EMAIL_BACKEND == "django.core.mail.backends.console.EmailBackend":
        print("Using console backend - emails will be printed to console")
        print("To send real emails, run: python configure_email.py")
        print()
    
    # Test basic email sending
    test_email = input("Enter your email address to test: ").strip()
    
    if not test_email:
        print("Email address is required for testing!")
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
        print("Test email sent successfully!")
        print(f"Check your inbox at: {test_email}")
        print()
        
        # Test verification email
        print("Testing verification email system...")
        User = get_user_model()
        factory = RequestFactory()
        request = factory.get('/')
        
        # Create a test user
        test_user = User.objects.create_user(
            username='testuser999',
            email=test_email,
            password='TestPass123',
            first_name='Test',
            last_name='User',
            is_active=False
        )
        
        print(f"Created test user: {test_user.email}")
        print("Sending verification email...")
        send_verification_email(test_user, request)
        print("Verification email sent!")
        print()
        print("Complete Registration Flow Test:")
        print("1. User registers → Account created (inactive)")
        print("2. Verification email sent → Check your inbox")
        print("3. User clicks link → Account activated automatically")
        print("4. User can login → Full access to system")
        
    except Exception as e:
        print(f"Email test failed: {e}")
        print()
        print("Common issues:")
        print("1. Gmail credentials not set correctly")
        print("2. 2-Factor Authentication not enabled")
        print("3. App Password not generated correctly")
        print("4. Internet connection issues")
        print()
        print("To fix: Run 'python configure_email.py' to set up Gmail credentials")

if __name__ == "__main__":
    test_email_system()

