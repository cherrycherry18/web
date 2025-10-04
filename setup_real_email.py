#!/usr/bin/env python3
"""
Setup Real Email Delivery for SOCRP
This script helps you configure Gmail SMTP to send real verification emails.
"""

import os
import re

def setup_real_email():
    print("=" * 60)
    print("Setup Real Email Delivery for SOCRP")
    print("=" * 60)
    print()
    print("Currently, emails are being sent to the console (Django terminal).")
    print("This script will help you set up Gmail SMTP to send real emails.")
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
        
        # Replace the email configuration
        new_email_config = f'''# Email Configuration
# Gmail SMTP (for real email delivery)
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = "smtp.gmail.com"
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = "{gmail}"
EMAIL_HOST_PASSWORD = "{app_password}"
DEFAULT_FROM_EMAIL = "noreply@socrp.local"

# Console backend (for testing - emails print to console)
# EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"'''
        
        # Find and replace the email configuration section
        import re
        pattern = r'# Email Configuration.*?(?=\n# CORS|\n# REST Framework|\Z)'
        content = re.sub(pattern, new_email_config, content, flags=re.DOTALL)
        
        with open(settings_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print()
        print("SUCCESS: Gmail configuration updated!")
        print()
        print("STEP 2: Test the System")
        print("-" * 30)
        print("1. Restart Django server: cd backend && python manage.py runserver")
        print("2. Start frontend: cd frontend && npm start")
        print("3. Register a new user")
        print("4. Check your email inbox for verification email")
        print()
        print("Your SOCRP system will now send real emails!")
        print(f"Test with email: {gmail}")
        
        return True
        
    except Exception as e:
        print(f"ERROR: Failed to update settings: {e}")
        return False

if __name__ == "__main__":
    setup_real_email()
