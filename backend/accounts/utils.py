from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.core.mail import send_mail
from django.conf import settings

def send_verification_email(user, request):
    uid = urlsafe_base64_encode(force_bytes(user.pk))
    token = default_token_generator.make_token(user)
    
    # Use the request to build the verification URL, with fallback for testing
    try:
        host = request.get_host()
        scheme = request.scheme
    except:
        # Fallback for testing or when request is not available
        host = "127.0.0.1:8000"
        scheme = "http"
    
    verify_url = f"{scheme}://{host}/api/auth/verify-email/{uid}/{token}/"
    
    subject = "Welcome to SOCRP - Verify Your Account"
    message = f"""
    Hello {user.first_name or user.username},
    
    Welcome to SOCRP! Thank you for registering with us.
    
    To complete your registration and activate your account, please click the verification link below:
    
    {verify_url}
    
    Your Account Details:
    • Name: {user.first_name} {user.last_name}
    • Email: {user.email}
    • Membership ID: Will be assigned after verification
    
    Important Notes:
    • This link will expire in 24 hours
    • Click the link to activate your account
    • You can then login and access all features
    
    If you didn't create this account, please ignore this email.
    
    Best regards,
    The SOCRP Team
    
    ---
    This is an automated message. Please do not reply to this email.
    """
    
    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [user.email],
            fail_silently=False,
        )
        print(f"SUCCESS: Verification email sent successfully to {user.email}")
    except Exception as e:
        print(f"ERROR: Failed to send verification email to {user.email}: {str(e)}")
        # Fallback: print to console if email sending fails
        print(f"Verification link for {user.email}: {verify_url}")

def verify_email_token(uidb64, token):
    from django.contrib.auth import get_user_model
    User = get_user_model()
    
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        return None
    
    if default_token_generator.check_token(user, token):
        return user
    return None
