# app/routes/page_routes.py

from flask import Blueprint, render_template, redirect, url_for

page_bp = Blueprint("pages", __name__)

@page_bp.route("/")
def index():
    return redirect(url_for("pages.login_page"))

@page_bp.route("/login")
def login_page():
    return render_template("login.html")

@page_bp.route("/teacher")
def teacher_page():
    return render_template("teacher.html")

@page_bp.route("/student")
def student_page():
    return render_template("student.html")