from extensions import db
from datetime import datetime

class AttendanceRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.Integer, db.ForeignKey("token_session.id"))
    student_id = db.Column(db.Integer, db.ForeignKey("user.id"))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationship to access record.student.username
    student = db.relationship("User", foreign_keys=[student_id])