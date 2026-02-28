import os
from flask import Flask
from config import Config
from extensions import db

from app.routes.page_routes import page_bp
from app.routes.auth_routes import auth_bp
from app.routes.teacher_routes import teacher_bp
from app.routes.student_routes import student_bp

def create_app():
    # Resolve frontend template/static dirs relative to this package
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'frontend'))

    app = Flask(
        __name__,
        template_folder=os.path.join(base_dir, 'templates'),
        static_folder=os.path.join(base_dir, 'static')
    )
    app.config.from_object(Config)

    db.init_app(app)

    app.register_blueprint(page_bp)
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(teacher_bp, url_prefix="/api/teacher")
    app.register_blueprint(student_bp, url_prefix="/api/student")

    with app.app_context():
        # Import models so SQLAlchemy registers their tables
        from app.models import user, token_session, attendance_session  # noqa
        db.create_all()

    return app