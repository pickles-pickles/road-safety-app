# 🚗 Driver Fatigue & Road Safety App

A mobile-first safety system for recording trips, ingesting phone sensor telemetry, detecting risky driving patterns, and producing explainable fatigue and safety insights.

## 🧱 Stack

### 📱 Mobile

- Expo + React Native
- TypeScript
- Redux Toolkit
- Expo Location
- Expo Sensors
- Expo Notifications
- Local storage via Expo-friendly storage modules

### 🖥️ Backend

- Django
- Django REST Framework
- PostgreSQL
- Celery
- Redis
- JWT authentication

### 📊 Observability

- Prometheus metrics
- Loki structured logs
- Grafana dashboards

## 📁 Project Layout

```text
.
├── backend/
│   ├── apps/
│   ├── config/
│   ├── manage.py
│   └── requirements.txt
├── mobile/
│   ├── src/
│   ├── App.tsx
│   ├── app.json
│   ├── babel.config.js
│   └── package.json
└── observability/
    ├── docker-compose.yml
    ├── prometheus.yml
    └── grafana/
```

> ✅ The mobile app is Expo-first. You do **not** need `mobile/android/` or `mobile/ios/` for normal local development.

## ✅ Prerequisites

Install these first:

- 🐳 Docker Desktop
- 🐍 Python 3.12+
- 🟢 Node.js 20+
- 📦 npm
- 🤖 Android Studio with Android SDK
- ☕ Java JDK, bundled with Android Studio is fine

For the smoothest Expo setup:

```powershell
npm install --global expo
```

You can also use Expo through `npx` without installing it globally.

## 🤖 Android Emulator Setup

This project is set up to run through Expo on an Android emulator.

When you run `npm run start` and press `a`, Expo uses Android tooling under the hood. Windows must be able to find:

- Android SDK
- `adb`
- an Android emulator or connected Android device

If you see this error:

```text
Failed to resolve the Android SDK path.
'adb' is not recognized as an internal or external command
```

### 1. Install Android Studio

Install Android Studio, then open:

```text
Android Studio → Settings → Languages & Frameworks → Android SDK
```

Install:

- Android SDK Platform
- Android SDK Platform-Tools
- Android SDK Build-Tools
- Android Emulator
- Android SDK Command-line Tools

The default Windows SDK path is usually:

```text
C:\Users\<your-user>\AppData\Local\Android\Sdk
```

### 2. Set Android Environment Variables

Set `ANDROID_HOME` and add Android tools to `Path` for the current terminal:

```powershell
$env:ANDROID_HOME="$env:LOCALAPPDATA\Android\Sdk"
$env:Path="$env:ANDROID_HOME\platform-tools;$env:ANDROID_HOME\emulator;$env:Path"
```

To persist those values for future terminals:

```powershell
[Environment]::SetEnvironmentVariable("ANDROID_HOME", "$env:LOCALAPPDATA\Android\Sdk", "User")
[Environment]::SetEnvironmentVariable("Path", "$env:LOCALAPPDATA\Android\Sdk\platform-tools;$env:LOCALAPPDATA\Android\Sdk\emulator;" + [Environment]::GetEnvironmentVariable("Path", "User"), "User")
```

Close and reopen PowerShell, then verify:

```powershell
adb version
```

### 3. Create an Emulator

Open Android Studio:

```text
Tools → Device Manager → Create Device
```

Recommended starter emulator:

```text
Pixel 7 / Pixel 8
API 35 or API 34
x86_64 system image
```

Start the emulator from Android Studio once so it finishes first boot.

### 4. Verify From This Project

Run:

```powershell
cd mobile
npm run android:doctor
```

You should see `adb version` and at least one available emulator.

You can list emulators directly with:

```powershell
cd mobile
npm run android:emulators
```

This project uses a script for emulator listing instead of calling `emulator` directly. That is intentional: `emulator -list-avds` only works when the Android SDK `emulator` folder is on your `Path`, while the project script can find it from `ANDROID_HOME`.

### 5. Start Expo On The Emulator

Start Expo:

```powershell
cd mobile
npm run start
```

Then press:

```text
a
```

Or launch Android directly:

```powershell
cd mobile
npm run android
```

This still does **not** require a checked-in `mobile/android/` folder. Expo uses the emulator through your installed Android SDK.

## 🐘 Database + Observability Setup

The database, Redis, Prometheus, Loki, and Grafana are defined in:

```text
observability/docker-compose.yml
```

### ▶️ Start PostgreSQL, Redis, Prometheus, Loki, and Grafana

From the repository root:

```powershell
cd observability
docker compose up -d
```

### 🔍 Check running services

```powershell
docker compose ps
```

### 🛑 Stop services

```powershell
docker compose down
```

### 🧹 Stop services and remove volumes

Use this only when you want to reset local data:

```powershell
docker compose down -v
```

### 🌐 Local service URLs

| Service | URL |
| --- | --- |
| PostgreSQL | `localhost:5432` |
| Redis | `localhost:6379` |
| Prometheus | `http://localhost:9090` |
| Loki | `http://localhost:3100` |
| Grafana | `http://localhost:3000` |

Default Grafana login:

```text
admin / admin
```

## 🖥️ Backend Setup

Run these after the database stack is up.

### 📦 Create and activate a virtual environment

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 📥 Install backend dependencies

```powershell
pip install -r requirements.txt
```

### 🧬 Create database migrations

```powershell
python manage.py makemigrations
```

### 🗄️ Apply migrations

```powershell
python manage.py migrate
```

### 👤 Create an admin user

```powershell
python manage.py createsuperuser
```

### ▶️ Start the Django API

```powershell
python manage.py runserver 0.0.0.0:8000
```

The backend will be available at:

```text
http://localhost:8000
```

### ⚙️ Start the Celery worker

Open a second backend terminal:

```powershell
cd backend
.\.venv\Scripts\Activate.ps1
celery -A config worker -l info
```

## 📱 Mobile Setup With Expo

Run these from a new terminal.

### 📥 Install mobile dependencies

```powershell
cd mobile
npm install
```

### ▶️ Start Expo

```powershell
npm run start
```

This opens the Expo developer tools in your terminal. From there you can:

- press `a` to open the Android emulator
- press `i` to open iOS on macOS

### 🤖 Start Android Through Expo

```powershell
cd mobile
npm run android
```

This runs:

```powershell
expo start --android
```

It does **not** require a checked-in `android/` folder.

It **does** require Android Studio, Android SDK, and `adb`.

### 🍎 Start iOS Through Expo

On macOS only:

```bash
cd mobile
npm run ios
```

### 🌐 Start Web

```powershell
cd mobile
npm run web
```

## 🔌 Mobile Backend URL

The mobile API client currently points to:

```text
http://10.0.2.2:8000/api
```

Use this for the Android emulator.

For Expo Go on a physical phone, change it to your computer's LAN IP address:

```text
http://YOUR_LAN_IP:8000/api
```

Example:

```text
http://192.168.1.25:8000/api
```

The file is:

```text
mobile/src/services/api/client.ts
```

## 📡 Backend API

### 🔐 Auth

| Method | Endpoint |
| --- | --- |
| `POST` | `/api/auth/register` |
| `POST` | `/api/auth/login` |

### 🛣️ Trips

| Method | Endpoint |
| --- | --- |
| `POST` | `/api/trips/start` |
| `POST` | `/api/trips/end` |
| `GET` | `/api/trips/history` |

### 📥 Event Ingestion

| Method | Endpoint |
| --- | --- |
| `POST` | `/api/events/telemetry` |
| `POST` | `/api/events/driving` |

### 📈 Analytics

| Method | Endpoint |
| --- | --- |
| `GET` | `/api/trips/<trip_id>/summary` |
| `GET` | `/api/user/safety-score` |

## 📊 Metrics

The backend exposes Prometheus metrics at:

```text
http://localhost:8000/metrics
```

Implemented metric names:

- `trip_started_total`
- `trip_duration_seconds`
- `hard_brake_events_total`
- `gps_accuracy_loss_total`
- `fatigue_score_avg`

## 🪵 Structured Logs

Backend and mobile events use JSON-shaped structured logs.

```json
{
  "event": "hard_brake",
  "trip_id": "trip-id",
  "value": -9.2,
  "speed": 52,
  "timestamp": "2026-06-03T12:00:00Z"
}
```

## 🧪 Quick Local Run Order

Start infrastructure:

```powershell
cd observability
docker compose up -d
```

Start backend:

```powershell
cd ..\backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
```

Start Celery in another terminal:

```powershell
cd backend
.\.venv\Scripts\Activate.ps1
celery -A config worker -l info
```

Start Expo:

```powershell
cd mobile
npm install
npm run start
```

Open Android through Expo:

```powershell
cd mobile
npm run android
```

## 🧭 Current Implementation Status

✅ Project scaffold  
✅ Expo-first mobile app  
✅ JWT auth endpoints  
✅ Trip start/end/history endpoints  
✅ Telemetry ingestion endpoint  
✅ Driving event ingestion endpoint  
✅ Rule-based driving event detection scaffold  
✅ Expo sensor stream scaffold  
✅ Rule-based fatigue score task  
✅ Structured log events  
✅ Prometheus metric definitions  
✅ Grafana dashboard provisioning  

## 🚧 Next Implementation Steps

1. Wire Expo location polling into the active trip lifecycle.
2. Add background location tasks with Expo Task Manager.
3. Add Expo notification fatigue warnings.
4. Add migrations and backend smoke tests.
