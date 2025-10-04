# 📧 Email Setup Guide for SOCRP

## Gmail SMTP Configuration

To send real verification emails to users, you need to configure Gmail SMTP settings.

### Step 1: Enable 2-Factor Authentication
1. Go to your Google Account settings
2. Navigate to Security
3. Enable 2-Factor Authentication if not already enabled

### Step 2: Generate App Password
1. In Google Account settings, go to Security
2. Under "2-Step Verification", click "App passwords"
3. Select "Mail" and "Other (custom name)"
4. Enter "SOCRP App" as the name
5. Copy the generated 16-character password

### Step 3: Update Settings
1. Open `backend/socrp_backend/settings.py`
2. Replace these lines:
   ```python
   EMAIL_HOST_USER = "your-gmail@gmail.com"  # Replace with your Gmail
   EMAIL_HOST_PASSWORD = "your-app-password"  # Replace with App Password
   ```

### Step 4: Test Email Sending
1. Start the Django server: `python manage.py runserver`
2. Register a new user through the frontend
3. Check the user's email inbox for the verification email

## Alternative: Use Console Backend for Development

If you want to see emails in console instead of sending real emails:

1. In `settings.py`, comment out the SMTP settings
2. Uncomment this line:
   ```python
   EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
   ```

## Email Features

✅ **Automatic email sending** after user registration  
✅ **Professional email template** with user details  
✅ **Verification link** that activates account  
✅ **24-hour link expiration** for security  
✅ **Fallback to console** if email sending fails  
✅ **No admin approval required** - automatic activation  

## Troubleshooting

- **"Authentication failed"**: Check your Gmail App Password
- **"Connection refused"**: Check internet connection
- **"Invalid credentials"**: Regenerate App Password
- **Emails not received**: Check spam folder

## Security Notes

- Never commit real email credentials to version control
- Use environment variables for production
- App passwords are safer than regular passwords
- Links expire after 24 hours for security
