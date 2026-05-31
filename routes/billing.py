from flask import Blueprint, render_template
from flask_login import login_required, current_user

from extensions import db
from models.file import File
from models.bill import Bill

billing_bp = Blueprint("billing", __name__)


@billing_bp.route("/generate-bill")
@login_required
def generate_bill():
    files = File.query.filter_by(user_id=current_user.id).all()

    total_storage = sum(file.file_size for file in files)

    free_limit = 100
    rate_per_mb = 0.10

    chargeable_storage = max(0, total_storage - free_limit)

    amount = chargeable_storage * rate_per_mb

    bill = Bill(
        total_storage=total_storage,
        chargeable_storage=chargeable_storage,
        amount=amount,
        user_id=current_user.id
    )
@billing_bp.route("/bill-history")
@login_required
def bill_history():
    bills = Bill.query.filter_by(user_id=current_user.id).all()
    return render_template("user/bill_history.html", bills=bills)
    db.session.add(bill)
    db.session.commit()

    return render_template(
        "user/bill.html",
        bill=bill
    )