# AlphaMandi (XYZ Mandi) Fullstack

Mandi price comparison for West Bengal crops. Static frontend + Flask API, both hosted on **Vercel**, with PostgreSQL on **Aiven**.

## Project structure

```text
├── public/                 # frontend (served by Vercel as static files)
│   ├── index.html
│   └── assets/
│       ├── css/styles.css
│       └── js/ (app.js, config.js)
├── api/
│   └── index.py            # Vercel entry point -> exposes the Flask app
├── backend/
│   ├── app.py              # Flask API (all /api/* routes)
│   ├── db.py               # PostgreSQL (Aiven) connection
│   ├── schema.sql
│   ├── seed_db.py          # drops + recreates tables, loads demo data
│   ├── ca.pem              # Aiven CA certificate (public)
│   └── .env.example
├── requirements.txt
├── vercel.json
└── .gitignore
```

## Environment variables

| Variable | Purpose |
|---|---|
| `DATABASE_URL` | PostgreSQL connection string (required) |
| `SECRET_KEY` | Signs login tokens (required) |
| `AIVEN_CA_CERT_PATH` | Path to CA cert, default `ca.pem` (optional) |
| `ALLOWED_ORIGINS` | Only for local dev when frontend and API use different ports. Not needed on Vercel. |

Never commit a real `.env`.

## Deploy on Vercel

1. Push this project to GitHub (the folder containing `vercel.json` must be the repo root).
2. On vercel.com: **Add New -> Project**, import the repo. Leave Framework Preset as **Other** and leave the build settings alone (`vercel.json` already sets the output directory).
3. Before deploying, open **Environment Variables** and add `DATABASE_URL` and `SECRET_KEY` (and optionally `AIVEN_CA_CERT_PATH`).
4. Deploy, then open `https://<your-project>.vercel.app/api/health`. You should see `{"status":"ok"}`.
5. If you need to create or reset the tables, run `python seed_db.py` **from your own computer** (see below) with `DATABASE_URL` pointing to the Aiven database. Vercel does not run it.

## Run locally

```bash
# one-time setup
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp backend/.env.example backend/.env   # then fill in DATABASE_URL and SECRET_KEY

# seed the database (WARNING: drops and recreates all tables)
cd backend && python seed_db.py && cd ..

# terminal 1: API on http://127.0.0.1:5000
cd backend && python app.py

# terminal 2: frontend on http://localhost:5500
python -m http.server 5500 --directory public
```

`config.js` uses `http://127.0.0.1:5000/api` on localhost and `/api` everywhere else.

## Demo accounts

`farmer@xyzmandi.demo`, `trader@xyzmandi.demo`, `admin@xyzmandi.demo`, all with password `Demo@123` (set `DEMO_PASSWORD` before seeding to change it). Do not use real data with these accounts.
