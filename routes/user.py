from flask import Blueprint, render_template
from flask_login import login_required, current_user

from models.file import File
from models.bill import Bill

user_bp = Blueprint("user", __name__)


@user_bp.route("/dashboard")
@login_required
def dashboard():
    files = File.query.filter_by(user_id=current_user.id).all()

    total_storage = sum(file.file_size for file in files)

    latest_bill = (
        Bill.query
        .filter_by(user_id=current_user.id)
        .order_by(Bill.id.desc())
        .first()
    )

    return render_template(
        "user/dashboard.html",
        files=files,
        total_storage=total_storage,
        bill=latest_bill
    )


@user_bp.route("/profile")
@login_required
def profile():
    return render_template(
        "user/profile.html",
        user=current_user
    )