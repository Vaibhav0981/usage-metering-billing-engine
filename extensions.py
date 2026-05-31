from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, current_user
from functools import wraps
from flask import redirect, url_for, flash

# Core extensions
db = SQLAlchemy()
login_manager = LoginManager()


# ---------------------------
# Admin Access Decorator
# ---------------------------
def admin_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != "admin":
            flash("Admin access only", "danger")
            return redirect(url_for("user.dashboard"))
        return func(*args, **kwargs)
    return wrapper