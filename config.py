import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///app.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    EDENAI_API_KEY = os.environ.get('EDENAI_API_KEY')
    PRICEAPI_API_KEY = os.environ.get('PRICEAPI_API_KEY')
    BUYER_PREMIUM = 0.25
    VAT = 0.20
