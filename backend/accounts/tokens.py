from django.core import signing

SALT = "socrp-email-verification"
DEFAULT_MAX_AGE = 60 * 60 * 24  # 1 day in seconds

def make_email_token(user_id):
    # returns a signed token (string)
    return signing.dumps({"user_id": str(user_id)}, salt=SALT)

def verify_email_token(token, max_age=DEFAULT_MAX_AGE):
    try:
        data = signing.loads(token, salt=SALT, max_age=max_age)
        return data.get("user_id")
    except Exception:
        return None
