# 📧 Email Setup Instructions - Get Real Emails in Your Inbox

## 🎯 **Problem Solved!**

You're getting "Registration successful! Please check your email for verification" but not receiving emails because the system is currently sending emails to the **Django terminal** instead of your inbox.

## 🔧 **Solution: Configure Gmail SMTP**

### **Step 1: Get Gmail App Password**

1. **Go to Google Account Settings**: https://myaccount.google.com/
2. **Security** → **2-Step Verification** (enable if needed)
3. **App passwords** → **Mail** → **Other** → **'SOCRP App'**
4. **Copy the 16-character password** (e.g., `abcd efgh ijkl mnop`)

### **Step 2: Update Email Configuration**

Edit the file: `backend/socrp_backend/settings.py`

**Find this section (around line 97-109):**
```python
# Email Configuration
# Option 1: Gmail SMTP (for production - requires Gmail App Password)
# EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
# EMAIL_HOST = "smtp.gmail.com"
# EMAIL_PORT = 587
# EMAIL_USE_TLS = True
# EMAIL_HOST_USER = "your-gmail@gmail.com"  # Replace with your Gmail
# EMAIL_HOST_PASSWORD = "your-app-password"  # Replace with your Gmail App Password
# DEFAULT_FROM_EMAIL = "noreply@socrp.local"

# Option 2: Console backend (for testing - emails print to console)
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
DEFAULT_FROM_EMAIL = "noreply@socrp.local"
```

**Replace it with:**
```python
# Email Configuration
# Gmail SMTP (for real email delivery)
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = "smtp.gmail.com"
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = "your-gmail@gmail.com"  # Replace with your Gmail
EMAIL_HOST_PASSWORD = "your-16-char-app-password"  # Replace with your App Password
DEFAULT_FROM_EMAIL = "noreply@socrp.local"

# Console backend (for testing - emails print to console)
# EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
```

### **Step 3: Replace Placeholder Values**

1. **Replace** `"your-gmail@gmail.com"` with your actual Gmail address
2. **Replace** `"your-16-char-app-password"` with your 16-character App Password

### **Step 4: Test the Setup**

1. **Restart Django server:**
   ```bash
   cd backend
   python manage.py runserver
   ```

2. **Register a new user** through your frontend

3. **Check your email inbox** for the verification email

## 🚀 **Quick Test**

After setup, you can test with:
```bash
python test_real_email.py
```

## ✅ **What You'll Get**

After setup, when users register:
1. ✅ **Registration successful** message appears
2. ✅ **Real verification email** sent to user's inbox
3. ✅ **Professional email template** with verification link
4. ✅ **Click link** → Account activated automatically
5. ✅ **User can login** and access all features

## 🔍 **Troubleshooting**

### **If emails still don't arrive:**
1. **Check spam folder**
2. **Verify Gmail App Password** is correct (16 characters)
3. **Make sure 2-Factor Authentication** is enabled
4. **Check Django server logs** for error messages

### **If you get authentication errors:**
1. **Regenerate App Password** from Google Account
2. **Make sure 2FA is enabled** before creating App Password
3. **Use the exact 16-character password** (no spaces)

## 🎉 **Result**

Once configured, your users will receive **real verification emails in their inboxes** instead of just seeing them in the Django terminal!

**Your email verification system will be fully functional for production use.**
