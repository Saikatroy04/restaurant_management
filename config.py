import os
from datetime import timedelta

# Get the absolute path to the instance folder
basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    """Application configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'restaurant-management-secret-key-2025'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///' + os.path.join(basedir, 'instance', 'restaurant.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    PERMANENT_SESSION_LIFETIME = timedelta(hours=24)
    SESSION_COOKIE_SECURE = False  # Set to True in production with HTTPS
    SESSION_COOKIE_HTTPONLY = False  # Changed to False for VS Code browser compatibility
    SESSION_COOKIE_SAMESITE = None  # Changed to None for better compatibility
    REMEMBER_COOKIE_HTTPONLY = False
    REMEMBER_COOKIE_SAMESITE = None
    
    # Restaurant settings
    NUMBER_OF_TABLES = 20
    TAX_RATE = 0.08  # 8% tax
    SERVICE_CHARGE = 0.10  # 10% service charge
