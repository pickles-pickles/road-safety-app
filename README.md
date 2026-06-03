# 🚗 Driver Fatigue & Road Safety App

A mobile-first safety system for recording driving trips, ingesting phone sensor telemetry, detecting risky driving patterns, and producing explainable fatigue and safety insights.

## 🧱 Stack

### 📱 Mobile

- React Native
- TypeScript
- Redux Toolkit
- MMKV local storage
- GPS, accelerometer, and gyroscope sensor hooks
- Push notification support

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
│   │   ├── accounts/
│   │   ├── analytics/
│   │   ├── events/
│   │   └── trips/
│   ├── config/
│   ├── manage.py
│   └── requirements.txt
├── mobile/
│   ├── src/
│   │   ├── features/
│   │   ├── sensors/
│   │   ├── services/api/
│   │   ├── storage/
│   │   ├── store/
│   │   └── telemetry/
│   ├── App.tsx
│   └── package.json
└── observability/
    ├── docker-compose.yml
    ├── prometheus.yml
    └── grafana/
```

## ✅ Prerequisites

Install these first:

- 🐳 Docker Desktop
- 🐍 Python 3.12+
- 🟢 Node.js 20+
- 📦 npm
- 📱 React Native environment for Android or iOS

For React Native native setup, follow the official environment guide for your platform:

```text
https://reactnative.dev/docs/set-up-your-environment
```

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

From the repository root:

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

Open a second terminal:

```powershell
cd backend
.\.venv\Scripts\Activate.ps1
celery -A config worker -l info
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

## 📱 Mobile Setup

Run these from a new terminal.

### 📥 Install mobile dependencies

```powershell
cd mobile
npm install
```

### ▶️ Start Metro

```powershell
npm run start
```

### 🤖 Run Android

Open another terminal:

```powershell
cd mobile
npm run android
```

### 🍎 Run iOS

On macOS only:

```bash
cd mobile
npm run ios
```

## 🔌 Mobile Backend URL

The mobile API client currently points to:

```text
http://localhost:8000/api
```

For Android Emulator, you may need to change this to:

```text
http://10.0.2.2:8000/api
```

The file is:

```text
mobile/src/services/api/client.ts
```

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

Prometheus scrapes the backend using:

```text
observability/prometheus.yml
```

## 🪵 Structured Logs

Backend and mobile events use JSON-shaped structured logs.

Example:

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

Use this order for a clean local start:

```powershell
cd observability
docker compose up -d
```

```powershell
cd ..\backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
```

In a second backend terminal:

```powershell
cd backend
.\.venv\Scripts\Activate.ps1
celery -A config worker -l info
```

In a mobile terminal:

```powershell
cd mobile
npm install
npm run start
```

In another mobile terminal:

```powershell
cd mobile
npm run android
```

## 🧭 Current Implementation Status

✅ Project scaffold  
✅ JWT auth endpoints  
✅ Trip start/end/history endpoints  
✅ Telemetry ingestion endpoint  
✅ Driving event ingestion endpoint  
✅ Rule-based driving event detection scaffold  
✅ Rule-based fatigue score task  
✅ Structured log events  
✅ Prometheus metric definitions  
✅ Grafana dashboard provisioning  

## 🚧 Next Implementation Steps

1. Wire live GPS updates into the mobile trip service.
2. Wire accelerometer and gyroscope subscriptions.
3. Add background location permissions.
4. Add push fatigue warnings.
5. Add migrations and backend smoke tests.
