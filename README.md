# 🛡️ ProxyShield — Secure Attendance System

A hackathon-built **proxy-proof attendance system** that uses **JWT authentication + device fingerprinting + QR codes** to ensure only the real student, on their registered device, can mark attendance.

---

## 🚀 Features

| Feature | Description |
|---------|-------------|
| 🔐 JWT Auth | Stateless token-based login for teacher & student |
| 📱 Device Fingerprinting | Binds each student account to a unique browser/device fingerprint |
| 📷 QR Attendance | Teacher generates a session QR; students scan it to mark attendance |
| 🚫 Proxy Detection | A student cannot mark attendance from a different device |
| 📊 Live Analytics | Teacher dashboard shows real-time attendance count + chart |
| 🌑 Dark UI | Glassmorphism design with animated gradients |

---

## 🗂️ Project Structure

```
Hackathon/
├── backend/
│   ├── app/
│   │   ├── __init__.py          # Flask app factory
│   │   ├── models/
│   │   │   ├── user.py          # User model (teacher / student)
│   │   │   ├── token_session.py # QR session model
│   │   │   └── attendance_session.py  # Attendance record model
│   │   ├── routes/
│   │   │   ├── auth_routes.py   # POST /api/auth/login
│   │   │   ├── teacher_routes.py# Session start/stop/stats
│   │   │   ├── student_routes.py# Device bind + mark attendance
│   │   │   └── page_routes.py   # Serves HTML pages
│   │   ├── services/
│   │   │   ├── auth_service.py
│   │   │   ├── teacher_service.py
│   │   │   └── student_service.py
│   │   └── utils/
│   │       ├── jwt_utlis.py     # JWT encode/decode helpers
│   │       └── decorators.py   # @token_required, @jwt_required, @role_required
│   ├── config.py                # App configuration
│   ├── extensions.py            # SQLAlchemy instance
│   ├── run.py                   # Entry point
│   └── seed.py                  # Creates test users
├── frontend/
│   ├── templates/
│   │   ├── login.html
│   │   ├── teacher.html
│   │   └── student.html
│   └── static/
│       └── style.css
├── requirements.txt
└── venv/
```

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.9+
- pip

### 1. Clone / Open the project

```powershell
cd C:\Users\KICHU\OneDrive\Desktop\Hackathon
```

### 2. Create & activate a virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

`requirements.txt` includes:
```
Flask==3.0.0
Flask-SQLAlchemy==3.1.1
Flask-CORS==4.0.0
PyJWT==2.8.0
Werkzeug==3.0.1
```

---

## 🏃 Running the App

```powershell
# From the backend/ directory
cd backend
..\venv\Scripts\python.exe run.py
```

> The server starts at **http://127.0.0.1:5000**

---

## 🌱 Seeding Test Users

Run once after first setup to create test accounts:

```powershell
cd backend
..\venv\Scripts\python.exe seed.py
```

This creates:

| Role | Username | Password |
|------|----------|----------|
| 👨‍🏫 Teacher | `teacher1` | `teacher123` |
| 👨‍🎓 Student | `student1` | `student123` |

---

## 🔄 How It Works

```
1. Teacher logs in   → JWT token issued
2. Teacher dashboard → clicks "Start New Session"
                     → backend generates UUID session token
                     → QR code rendered on screen
3. Student logs in   → device fingerprint captured via FingerprintJS
                     → fingerprint auto-bound to student account
4. Student scans QR  → decoded token + fingerprint sent to backend
5. Backend checks:
     ✅ Valid JWT          (not expired)
     ✅ Device fingerprint (matches registered device)
     ✅ Session active     (teacher hasn't stopped it)
     ✅ Not duplicate      (student hasn't already marked)
     ➜ Attendance record inserted into DB
6. Teacher dashboard → real-time counter + chart updates every 3s
```

---

## 🔌 API Reference

### Auth
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/login` | Login, receive JWT |

**Request body:**
```json
{ "username": "student1", "password": "student123" }
```

### Teacher *(requires JWT + teacher role)*
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/teacher/session/start` | Start a new QR session |
| POST | `/api/teacher/session/stop` | Stop active session |
| GET | `/api/teacher/stats` | Attendance counts + chart data |

### Student *(requires JWT + student role)*
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/student/device/bind` | Bind device fingerprint |
| POST | `/api/student/attendance/mark` | Mark attendance via QR token |

**Mark attendance request body:**
```json
{ "qr_token": "<uuid from QR>", "fingerprint": "<device fingerprint>" }
```

---

## 🛠️ Troubleshooting

| Problem | Fix |
|---------|-----|
| CSS not loading | Make sure Flask serves `frontend/static/` — check `app/__init__.py` |
| `ModuleNotFoundError: flask` | Run with `..\venv\Scripts\python.exe run.py` from `backend/` |
| QR scan doesn't mark attendance | Check the error message shown on the student page — common causes: device mismatch, expired session, or duplicate mark |
| `Device mismatch` error | Log out and log back in as student — this rebinds the fingerprint |
| Teachers see 401 | JWT may have expired (5 hr limit) — log out and log back in |

---

## 🧰 Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python · Flask · SQLAlchemy · PyJWT · Werkzeug |
| Database | SQLite (`attendance.db`) |
| Frontend | Vanilla HTML/CSS/JS |
| Device ID | [FingerprintJS v3](https://github.com/fingerprintjs/fingerprintjs) |
| QR Generate | [qrcodejs](https://github.com/davidshimjs/qrcodejs) |
| QR Scan | [html5-qrcode](https://github.com/mebjas/html5-qrcode) |
| Charts | [Chart.js](https://www.chartjs.org/) |

---

## 📄 License

MIT — built for hackathon purposes.
