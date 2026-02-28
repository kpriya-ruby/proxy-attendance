# app/services/student_service.py

from flask import jsonify
from app.models.user import User
from app.models.token_session import TokenSession
from app.models.attendance_session import AttendanceRecord
from extensions import db

def bind_device_service(current_user, data):

    fingerprint = data.get("fingerprint")

    if not fingerprint:
        return jsonify({"message": "Device fingerprint required"}), 400

    if current_user.device_fingerprint:

        if current_user.device_fingerprint != fingerprint:
            return jsonify({
                "message": "Account already bound to another device!"
            }), 403

        return jsonify({"message": "Device already bound"}), 200

    existing_device = User.query.filter_by(
        device_fingerprint=fingerprint
    ).first()

    if existing_device:
        return jsonify({
            "message": "Device already bound to another student!"
        }), 403

    current_user.device_fingerprint = fingerprint
    db.session.commit()

    return jsonify({"message": "Device bound successfully"}), 200


def mark_attendance_service(current_user, data):

    # Trim whitespace — html5-qrcode sometimes appends newlines/spaces
    qr_token = (data.get("qr_token") or "").strip()
    fingerprint = (data.get("fingerprint") or "").strip()

    if not qr_token:
        return jsonify({"message": "Missing QR token"}), 400

    # ── Device fingerprint check ──────────────────────────────
    # If student has NO fingerprint in DB yet (first use), auto-bind now
    if not current_user.device_fingerprint:
        if fingerprint:
            existing = User.query.filter_by(device_fingerprint=fingerprint).first()
            if existing and existing.id != current_user.id:
                return jsonify({"message": "Device already bound to another student!"}), 403
            current_user.device_fingerprint = fingerprint
            db.session.commit()
        # If fingerprint also missing from request, skip check (allow for testing)

    elif fingerprint and current_user.device_fingerprint != fingerprint:
        # Student has a registered device but is using a different one
        return jsonify({"message": "Device mismatch! Use the device you registered with."}), 403

    # ── QR Session lookup ─────────────────────────────────────
    session = TokenSession.query.filter_by(
        session_token=qr_token,
        is_active=True
    ).first()

    if not session:
        return jsonify({
            "message": "Invalid or expired QR session. Ask teacher to regenerate."
        }), 404

    # ── Duplicate attendance guard ────────────────────────────
    existing_record = AttendanceRecord.query.filter_by(
        session_id=session.id,
        student_id=current_user.id
    ).first()

    if existing_record:
        return jsonify({"message": "Attendance already marked for this session!"}), 200

    # ── Mark attendance ───────────────────────────────────────
    new_record = AttendanceRecord(
        session_id=session.id,
        student_id=current_user.id
    )

    db.session.add(new_record)
    db.session.commit()

    return jsonify({"message": "Attendance marked successfully!"}), 201