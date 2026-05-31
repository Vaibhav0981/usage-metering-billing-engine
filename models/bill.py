from datetime import datetime
from extensions import db


class Bill(db.Model):
    __tablename__ = "bills"

    id = db.Column(db.Integer, primary_key=True)

    total_storage = db.Column(db.Float, nullable=False)

    chargeable_storage = db.Column(db.Float, nullable=False)

    amount = db.Column(db.Float, nullable=False)

    generated_date = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )