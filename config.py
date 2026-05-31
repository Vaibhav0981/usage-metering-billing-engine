class Config:
    SECRET_KEY = "storage_billing_secret_key"

    SQLALCHEMY_DATABASE_URI = "sqlite:///storage_billing.db"

    SQLALCHEMY_TRACK_MODIFICATIONS = False