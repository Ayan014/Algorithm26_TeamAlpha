"""Vercel entry point: exposes the Flask app in backend/app.py as a serverless function."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "backend"))

from app import app  # noqa: E402,F401  (Vercel looks for a WSGI object named `app`)
