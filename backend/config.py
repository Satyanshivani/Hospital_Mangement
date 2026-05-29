import os
from dotenv import load_dotenv

load_dotenv()

class BaseConfig:
    SQL_ALCHEMY_TRACK_MODIFICATIONS = False

class LocalDevelopmentConfig(BaseConfig):
    SQLALCHEMY_DATABASE_URI = "sqlite:///hospital_management.sqlite3"
    DEBUG = True
    SECRET_KEY = os.environ.get("SECRET_KEY") or "very-secret-key"
    SECURITY_PASSWORD_SALT = os.environ.get("SECURITY_PASSWORD_SALT") or "salty-salt"

    SECURITY_PASSWORD_HASH = 'argon2'
    SECURITY_TOKEN_AUTHENTICATION_HEADER = 'Authentication-Token'
    # Enable token authentication
    SECURITY_TOKEN_MAX_AGE = 3600 # 1 hour
    # Ensure tokens are returned after login (though we are doing it manually)
    WTF_CSRF_ENABLED = False

