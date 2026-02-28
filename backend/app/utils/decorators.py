from functools import wraps
from flask import request, jsonify
from app.utils.jwt_utlis import decode_token
from app.models.user import User


def token_required(roles=None):
    """
    Decorator for routes that need JWT auth + optional role check.
    Passes current_user as the first argument to the view function.
    Usage: @token_required(roles=["student"])
    """
    def decorator(f):
        @wraps(f)
        def decorated(*args, **kwargs):
            auth_header = request.headers.get("Authorization")

            if not auth_header:
                return jsonify({"message": "Token missing"}), 401

            try:
                token = auth_header.split(" ")[1]
            except IndexError:
                return jsonify({"message": "Invalid token format"}), 401

            payload = decode_token(token)

            if not payload:
                return jsonify({"message": "Invalid or expired token"}), 401

            user = User.query.get(payload["user_id"])

            if not user:
                return jsonify({"message": "User not found"}), 404

            if roles and user.role not in roles:
                return jsonify({"message": "Access denied"}), 403

            return f(user, *args, **kwargs)

        return decorated
    return decorator


def jwt_required(f):
    """
    Protect route with JWT authentication.
    Stores current_user on request object for use with role_required.
    """
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization")

        if not auth_header:
            return jsonify({"message": "Token missing"}), 401

        try:
            token = auth_header.split(" ")[1]
        except IndexError:
            return jsonify({"message": "Invalid token format"}), 401

        payload = decode_token(token)

        if not payload:
            return jsonify({"message": "Invalid or expired token"}), 401

        user = User.query.get(payload["user_id"])

        if not user:
            return jsonify({"message": "User not found"}), 404

        request.current_user = user
        return f(*args, **kwargs)

    return decorated


def role_required(role):
    """
    Restrict access based on user role.
    Must be used after @jwt_required.
    """
    def wrapper(f):
        @wraps(f)
        def decorated(*args, **kwargs):
            user = request.current_user

            if user.role != role:
                return jsonify({"message": "Access denied"}), 403

            return f(*args, **kwargs)
        return decorated
    return wrapper