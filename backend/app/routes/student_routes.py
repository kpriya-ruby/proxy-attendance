# app/routes/student_routes.py

from flask import Blueprint, request
from app.utils.decorators import token_required
from app.services.student_service import (
    bind_device_service,
    mark_attendance_service
)

student_bp = Blueprint("student", __name__)

@student_bp.route("/device/bind", methods=["POST"])
@token_required(roles=["student"])
def bind_device(current_user):
    return bind_device_service(current_user, request.get_json())

@student_bp.route("/attendance/mark", methods=["POST"])
@token_required(roles=["student"])
def mark_attendance(current_user):
    return mark_attendance_service(current_user, request.get_json())