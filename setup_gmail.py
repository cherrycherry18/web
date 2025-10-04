#!/usr/bin/env python3
"""
Simple Gmail Setup for SOCRP
This script helps you configure Gmail SMTP for sending verification emails.
"""

import os
import re

def setup_gmail():
    print("=" * 60)
    print("Gmail Setup for SOCRP Email Verification")
    print("=" * 60)
    print()
    print("To send verification emails, you need to configure Gmail SMTP.")
    print()
    print("STEP 1: Get Gmail App Password")
    print("-" * 30)
    print("1. Go to: https://myaccount.google.com/")
    print("2. Security -> 2-Step Verification (enable if needed)")
    print("3. App passwords -> Mail -> Other -> 'SOCRP App'")
    print("4. Copy the 16-character password")
    print()
    
    # Get Gmail address
    while True:
        gmail = input("Enter your Gmail address: ").strip()
        if re.match(r'^[a-zA-Z0-9._%+-]+@gmail\.com$', gmail):
            break
        print("Please enter a valid Gmail address (e.g., yourname@gmail.com)")
    
    # Get App Password
    while True:
        app_password = input("Enter your 16-character App Password: ").strip()
        if len(app_password.replace(' ', '')) == 16:
            break
        print("App Password should be 16 characters (e.g., abcd efgh ijkl mnop)")
    
    # Update settings.py
    settings_path = "backend/socrp_backend/settings.py"
    
    try:
        with open(settings_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace placeholder values
        content = content.replace(
            'EMAIL_HOST_USER = "your-gmail@gmail.com"',
            f'EMAIL_HOST_USER = "{gmail}"'
        )
        content = content.replace(
            'EMAIL_HOST_PASSWORD = "your-app-password"',
            f'EMAIL_HOST_PASSWORD = "{app_password}"'
        )
        
        with open(settings_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print()
        print("SUCCESS: Gmail configuration updated!")
        print()
        print("STEP 2: Test the System")
        print("-" * 30)
        print("1. Start Django server: cd backend && python manage.py runserver")
        print("2. Start frontend: cd frontend && npm start")
        print("3. Register a new user")
        print("4. Check email inbox for verification email")
        print()
        print("Your SOCRP system is now ready to send real emails!")
        print(f"Test with email: {gmail}")
        
        return True
        
    except Exception as e:
        print(f"ERROR: Failed to update settings: {e}")
        return False

if __name__ == "__main__":
    setup_gmail()
