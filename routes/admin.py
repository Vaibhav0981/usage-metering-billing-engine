from flask import Blueprint, render_template
from flask_login import login_required

from models.user import User
from models.file import File
from models.bill import Bill

admin_bp = Blueprint("admin", __name__)


@admin_bp.route("/admin")
@login_required
def admin_dashboard():
    users = User.query.all()
    files = File.query.all()
    bills = Bill.query.all()

    total_users = len(users)
    total_files = len(files)

    total_revenue = sum(
        bill.amount for bill in bills
    )

    total_storage = sum(
        file.file_size for file in files
    )

    return render_template(
        "admin/dashboard.html",
        total_users=total_users,
        total_files=total_files,
        total_storage=total_storage,
        total_revenue=total_revenue
    )


@admin_bp.route("/admin/users")
@login_required
def users():
    return render_template(
        "admin/users.html",
        users=User.query.all()
    )


@admin_bp.route("/admin/files")
@login_required
def files():
    return render_template(
        "admin/files.html",
        files=File.query.all()
    )


@admin_bp.route("/admin/revenue")
@login_required
def revenue():
    return render_template(
        "admin/revenue.html",
        bills=Bill.query.all()
    )