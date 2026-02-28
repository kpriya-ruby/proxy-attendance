"""
seed.py - Run once to create a teacher and a student account for testing.
Usage:  python seed.py   (from the backend/ directory)
"""

from app import create_app
from extensions import db
from app.models.user import User
from werkzeug.security import generate_password_hash

app = create_app()

with app.app_context():
    # Avoid duplicate entries on re-runs
    if not User.query.filter_by(username="teacher1").first():
        teacher = User(
            username="teacher1",
            password_hash=generate_password_hash("teacher123"),
            role="teacher"
        )
        db.session.add(teacher)
        print("Created teacher: teacher1 / teacher123")

    if not User.query.filter_by(username="student1").first():
        student = User(
            username="student1",
            password_hash=generate_password_hash("student123"),
            role="student"
        )
        db.session.add(student)
        print("Created student: student1 / student123")

    db.session.commit()
    print("Seed complete!")
