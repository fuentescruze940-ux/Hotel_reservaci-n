import os


class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DATABASE_URL',
        'mysql+pymysql://hotel_user:hotel123@localhost:3306/hotel_db'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False