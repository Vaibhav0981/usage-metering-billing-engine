from extensions import db


class File(db.Model):
    __tablename__ = "files"

    id = db.Column(db.Integer, primary_key=True)

    file_name = db.Column(db.String(200), nullable=False)

    file_type = db.Column(db.String(50), nullable=False)

    file_size = db.Column(db.Float, nullable=False)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )