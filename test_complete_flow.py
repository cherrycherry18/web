#!/usr/bin/env python3
"""
Complete Registration Flow Test
This script tests the entire registration and email verification process.
"""

import os
import sys
import django
import requests
import json

# Add the backend directory to Python path
sys.path.append('backend')

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socrp_backend.settings')
django.setup()

from django.contrib.auth import get_user_model
from django.conf import settings

def test_complete_flow():
    print("=" * 60)
    print("Complete Registration Flow Test")
    print("=" * 60)
    print()
    
    # Check if Django server is running
    try:
        response = requests.get("http://127.0.0.1:8000/api/auth/register/", timeout=5)
        print("Django server is running")
    except requests.exceptions.RequestException:
        print("Django server is not running!")
        print("Please start it with: cd backend && python manage.py runserver")
        return
    
    print()
    print("Current Email Configuration:")
    print(f"Backend: {settings.EMAIL_BACKEND}")
    print(f"From Email: {settings.DEFAULT_FROM_EMAIL}")
    print()
    
    # Test registration
    test_email = f"testuser{int(__import__('time').time())}@example.com"
    registration_data = {
        "full_name": "Test User",
        "email": test_email,
        "phone": "1234567890",
        "password": "TestPass123"
    }
    
    print(f"Testing registration with email: {test_email}")
    print("Sending registration request...")
    
    try:
        response = requests.post(
            "http://127.0.0.1:8000/api/auth/register/",
            json=registration_data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 201:
            print("Registration successful!")
            print("Response:", response.json())
            
            # Check if user was created
            User = get_user_model()
            try:
                user = User.objects.get(email=test_email)
                print(f"User created: {user.email}")
                print(f"   Active: {user.is_active}")
                print(f"   Email Verified: {user.is_email_verified}")
                
                if not user.is_active:
                    print("User is inactive (waiting for email verification)")
                    print()
                    print("VERIFICATION EMAIL SHOULD BE SENT!")
                    print("Check the Django server terminal for the email content.")
                    print("The email should contain a verification link.")
                    print()
                    print("To complete the test:")
                    print("1. Look for the verification email in Django terminal")
                    print("2. Copy the verification link")
                    print("3. Paste it in your browser to activate the account")
                    
                else:
                    print("User is already active - email verification may have failed")
                    
            except User.DoesNotExist:
                print("User was not created in database")
                
        else:
            print(f"Registration failed: {response.status_code}")
            print("Response:", response.text)
            
    except Exception as e:
        print(f"Error during registration test: {e}")
    
    print()
    print("=" * 60)
    print("Test completed!")
    print("=" * 60)

if __name__ == "__main__":
    test_complete_flow()
