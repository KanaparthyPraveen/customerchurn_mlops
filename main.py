"""
Customer Churn Prediction - Standard Application Entrypoint
Run this script to launch the unified FastAPI web service and frontend interface:
    python main.py
"""
import os
import sys
import threading
import webbrowser
from pathlib import Path
import uvicorn

# Add project root to sys.path
BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from app.main import app


def open_browser(port: int):
    """Automatically open the browser to the web UI if not in a headless environment."""
    if os.environ.get("NO_BROWSER") or os.environ.get("DOCKER_CONTAINER"):
        return
    try:
        webbrowser.open(f"http://localhost:{port}/")
    except Exception:
        pass


def main():
    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", 8000))

    print("=" * 68)
    print("        CUSTOMER CHURN PREDICTION SYSTEM (MLOps)")
    print("=" * 68)
    print(" Starting unified web server (FastAPI Backend + HTML Frontend)...")
    print(f" -> Localhost Web UI  : http://localhost:{port}/")
    print(f" -> Loopback IP       : http://127.0.0.1:{port}/")
    print(f" -> Prediction Form   : http://localhost:{port}/prediction")
    print(f" -> API Docs (Swagger): http://localhost:{port}/docs")
    print(f" -> Health Check      : http://localhost:{port}/health")
    print("=" * 68)
    print(" Press CTRL+C to stop the server at any time.\n")

    threading.Timer(1.5, open_browser, args=(port,)).start()
    uvicorn.run(app, host=host, port=port)


if __name__ == "__main__":
    main()
