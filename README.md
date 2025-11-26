# Localink Backend

Flask + Firebase backend for the Localink community app. It exposes RESTful APIs under the `/api` prefix to handle authentication, community channels, marketplace items, events, chat, and notifications.

## Core Features
- Email/password signup & login (Firebase Auth) with session tracking.
- Community channels with join requests and geohash-based discovery.
- Marketplace items (for sale, giveaway, lost & found) with image uploads to Firebase Storage.
- Events linked to channels and stored in Firebase Realtime Database.
- Community and private chats with message pagination.
- Notifications and in-app advertisements.

## Tech Stack
- Python 3.x, Flask, Flask-RESTful, Flask-Cors
- Firebase Realtime Database, Authentication, Storage via Pyrebase
- Pydantic for request/DB models; Geopy/Geohash2 for distance utilities

## Project Layout
- `app.py` – application entrypoint; mounts all routes at `/api`.
- `controllers/` – business logic for users, channels, items, events, chats, ads, notifications.
- `routes/` – Flask-RESTful resources and URL mappings.
- `models/` – Pydantic models and enums (items, channels, events, messages, users).
- `utils/` – Firebase helpers, image upload, distance calculations, dashboard helpers.
- `middlewares/` – `login_required` decorator that checks Firebase session via `Authorization: Bearer <uid>`.
- `config/firebase_config.py` – loads Firebase settings and the service account JSON.
- `rules.json` – Firebase Realtime Database rules/index hints.

## Prerequisites
- Python 3.10+ and `pip`
- A Firebase project with Realtime Database and Storage enabled
- A Firebase service account key JSON

## Setup
1) Clone the repository and open it in your terminal.  
2) (Recommended) create a virtual env:
```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\\Scripts\\activate
```
3) Install dependencies:
```bash
pip install -r requirements.txt
```
4) Add Firebase credentials: place your service account JSON at `config/serviceAccountKey.json`. Update values in `config/firebase_config.py` if you use a different Firebase project.

## Run Locally
```bash
python app.py
```
- Starts on `http://localhost:5000` with `debug=True` (set `debug=False` in `app.py` before production).
- API base path: `http://localhost:5000/api`

## Authentication
- Protected endpoints expect `Authorization: Bearer <uid>` where `<uid>` is the Firebase user ID returned at login.
- Sessions are tracked in the Realtime Database under `users/<uid>/session`; missing/expired sessions return 401.

## API Surface (summary)
All paths are relative to `/api`.
- Users: `POST /users/signup`, `POST /users/login`, `GET /users/logout`, `GET /users/dashboard`, `GET|PUT /users/profile`, `PUT /users/location`
- Channels: `GET|POST /community/channels`, `GET|POST /community/channels/<channel_id>`, `GET /community/channels/<channel_id>/requests`, `PUT /community/channels/requests/<request_id>`
- Items: `GET|POST /items`, `GET /items/<item_id>`
- Events: `GET|POST /events`, `GET /events/<event_id>`
- Ads: `GET|POST /ads`, `GET /ads/<ad_id>`
- Notifications: `GET /notifications`
- Community chat: `PUT /chats/community/<community_id>`, `GET|POST /chats/community/<community_id>/messages`
- Private chat: `GET|POST|DELETE /chats/private`, `GET|POST /chats/private/<chat_id>/messages`

## Firebase Notes
- `config/serviceAccountKey.json` is required at runtime; keep it out of version control.
- `rules.json` contains database indexes you can apply in the Firebase console for better query performance.

## Troubleshooting
- **Missing credentials**: ensure `config/serviceAccountKey.json` exists and matches `firebase_config.py`.
- **401 Unauthorized**: add `Authorization: Bearer <uid>` from the latest login; check that `users/<uid>/session` exists in Realtime DB.
- **Pip/SSL issues**: upgrade pip (`python -m pip install --upgrade pip`) and retry.
- **Production**: disable `debug=True`, consider running behind a WSGI server (e.g., gunicorn) and tighten Firebase rules.
