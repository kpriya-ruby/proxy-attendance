# app/services/teacher_service.py

import uuid
from flask import jsonify
from app.models.token_session import TokenSession
from app.models.attendance_session import AttendanceRecord
from extensions import db

def start_session_service(current_user):

    # Deactivate old sessions
    active_sessions = TokenSession.query.filter_by(
        teacher_id=current_user.id,
        is_active=True
    ).all()

    for session in active_sessions:
        session.is_active = False

    # Generate new session token
    session_token = str(uuid.uuid4())

    new_session = TokenSession(
        teacher_id=current_user.id,
        session_token=session_token,
        is_active=True
    )

    db.session.add(new_session)
    db.session.commit()

    return jsonify({
        "message": "Session started",
        "session_token": session_token,
        "session_id": new_session.id
    }), 201


def stop_session_service(current_user):

    active_session = TokenSession.query.filter_by(
        teacher_id=current_user.id,
        is_active=True
    ).first()

    if not active_session:
        return jsonify({"message": "No active session found"}), 404

    active_session.is_active = False
    db.session.commit()

    return jsonify({"message": "Session stopped successfully"}), 200


def get_stats_service(current_user):

    recent_sessions = TokenSession.query.filter_by(
        teacher_id=current_user.id
    ).order_by(TokenSession.created_at.desc()).limit(5).all()

    chart_labels = []
    chart_data = []

    for session in reversed(recent_sessions):
        count = AttendanceRecord.query.filter_by(
            session_id=session.id
        ).count()

        chart_labels.append(session.created_at.strftime("%H:%M %d/%m"))
        chart_data.append(count)

    active_session = TokenSession.query.filter_by(
        teacher_id=current_user.id,
        is_active=True
    ).first()

    active_session_data = None

    if active_session:
        records = AttendanceRecord.query.filter_by(
            session_id=active_session.id
        ).all()

        student_names = [r.student.username for r in records]

        active_session_data = {
            "token": active_session.session_token,
            "attendance_count": len(records),
            "students": student_names
        }

    return jsonify({
        "chart_labels": chart_labels,
        "chart_data": chart_data,
        "active_session": active_session_data
    }), 200