"""
Vercel Serverless Function Entrypoint
Vercel uses this file as the ASGI handler for the FastAPI backend and frontend.
"""
from pathlib import Path
import sys

# Ensure the repository root is in sys.path so 'app' and 'src' modules can be imported
BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from app.main import app

