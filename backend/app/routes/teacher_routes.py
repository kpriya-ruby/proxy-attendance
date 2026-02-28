# app/routes/teacher_routes.py

from flask import Blueprint, request
from app.utils.decorators import jwt_required, role_required
from app.services.teacher_service import (
    start_session_service,
    stop_session_service,
    get_stats_service
)

teacher_bp = Blueprint("teacher", __name__)

@teacher_bp.route("/session/start", methods=["POST"])
@jwt_required
@role_required("teacher")
def start_session():
    return start_session_service(request.current_user)


@teacher_bp.route("/session/stop", methods=["POST"])
@jwt_required
@role_required("teacher")
def stop_session():
    return stop_session_service(request.current_user)


@teacher_bp.route("/stats", methods=["GET"])
@jwt_required
@role_required("teacher")
def get_stats():
    return get_stats_service(request.current_user)