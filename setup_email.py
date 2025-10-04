#!/usr/bin/env python3
"""
Email Setup Script for SOCRP
This script helps you configure Gmail SMTP for sending verification emails.
"""

import os
import sys

def setup_email_credentials():
    print("=" * 60)
    print("📧 SOCRP Email Setup")
    print("=" * 60)
    print()
    print("To send verification emails to users, you need to configure Gmail SMTP.")
    print()
    print("Step 1: Create Gmail App Password")
    print("-" * 30)
    print("1. Go to: https://myaccount.google.com/")
    print("2. Click 'Security' → '2-Step Verification' (enable if needed)")
    print("3. Click 'App passwords' under 2-Step Verification")
    print("4. Select 'Mail' → 'Other (custom name)'")
    print("5. Enter 'SOCRP App' as name")
    print("6. Copy the 16-character password (like: abcd efgh ijkl mnop)")
    print()
    
    gmail = input("Enter your Gmail address: ").strip()
    app_password = input("Enter your 16-character App Password: ").strip()
    
    if not gmail or not app_password:
        print("❌ Both Gmail and App Password are required!")
        return False
    
    # Update settings.py
    settings_path = "backend/socrp_backend/settings.py"
    
    try:
        with open(settings_path, 'r') as f:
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
        
        with open(settings_path, 'w') as f:
            f.write(content)
        
        print()
        print("✅ Email configuration updated successfully!")
        print()
        print("Step 2: Test Email Sending")
        print("-" * 30)
        print("1. Start Django server: python manage.py runserver")
        print("2. Register a new user through the frontend")
        print("3. Check the user's email inbox for verification email")
        print()
        print("🎉 Your SOCRP system is now ready to send real emails!")
        
        return True
        
    except Exception as e:
        print(f"❌ Error updating settings: {e}")
        return False

if __name__ == "__main__":
    setup_email_credentials()

