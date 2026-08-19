import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    # Security
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

    # Database
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(BASE_DIR, 'database', 'database.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # App-specific settings
    BASE_URL = os.environ.get('BASE_URL', 'http://127.0.0.1:5000')
    SHORT_CODE_LENGTH = 6