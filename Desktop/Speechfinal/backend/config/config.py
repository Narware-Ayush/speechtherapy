
from dotenv import load_dotenv
import os

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")
    UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER", "uploads")

    SQLALCHEMY_DATABASE_URI = (os.getenv("POSTGRESQL_URI")
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
