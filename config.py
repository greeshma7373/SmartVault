class Config:
    SECRET_KEY = "smartvault_secret_key"
    SQLALCHEMY_DATABASE_URI = "postgresql://postgres:post9849@localhost/smartvault"
    SQLALCHEMY_TRACK_MODIFICATIONS = False