# app/services/auth_service.py

from flask import jsonify
from werkzeug.security import check_password_hash
from app.models.user import User
from app.utils.jwt_utlis import generate_token


def login_user(data):

    if not data or not data.get("username") or not data.get("password"):
        return jsonify({"message": "Missing credentials"}), 400

    user = User.query.filter_by(username=data["username"]).first()

    if not user or not check_password_hash(user.password_hash, data["password"]):
        return jsonify({"message": "Invalid username or password"}), 401

    token = generate_token(user)

    needs_device_bind = False
    if user.role == "student" and not user.device_fingerprint:
        needs_device_bind = True

    return jsonify({
        "token": token,
        "role": user.role,
        "username": user.username,
        "needs_device_bind": needs_device_bind
    }), 200