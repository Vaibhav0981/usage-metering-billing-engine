from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required, current_user

from extensions import db
from models.file import File

file_bp = Blueprint("file", __name__)


@file_bp.route("/add-file", methods=["GET", "POST"])
@login_required
def add_file():
    if request.method == "POST":
        file = File(
            file_name=request.form["file_name"],
            file_type=request.form["file_type"],
            file_size=float(request.form["file_size"]),
            user_id=current_user.id
        )

        db.session.add(file)
        db.session.commit()

        return redirect(url_for("user.dashboard"))

    return render_template("user/add_file.html")


@file_bp.route("/edit-file/<int:file_id>", methods=["GET", "POST"])
@login_required
def edit_file(file_id):
    file = File.query.get_or_404(file_id)

    if request.method == "POST":
        file.file_name = request.form["file_name"]
        file.file_type = request.form["file_type"]
        file.file_size = float(request.form["file_size"])

        db.session.commit()

        return redirect(url_for("user.dashboard"))

    return render_template(
        "user/edit_file.html",
        file=file
    )


@file_bp.route("/delete-file/<int:file_id>")
@login_required
def delete_file(file_id):
    file = File.query.get_or_404(file_id)

    db.session.delete(file)
    db.session.commit()

    return redirect(url_for("user.dashboard"))