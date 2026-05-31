from flask import Flask, redirect, url_for
from extensions import db, login_manager


def create_app():
    app = Flask(__name__)

    # Configuration
    app.config['SECRET_KEY'] = 'storage_billing_secret_key'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///storage_billing.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)

    login_manager.login_view = "auth.login"

    # Import models
    from models.user import User
    from models.file import File
    from models.bill import Bill

    # Import blueprints
    from routes.auth import auth_bp
    from routes.user import user_bp
    from routes.file_routes import file_bp
    from routes.billing import billing_bp
    from routes.admin import admin_bp

    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(file_bp)
    app.register_blueprint(billing_bp)
    app.register_blueprint(admin_bp)

    # Home route
    @app.route("/")
    def home():
        return redirect(url_for("auth.login"))

    # Create database tables
    with app.app_context():
        db.create_all()

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)