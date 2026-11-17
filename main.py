"""
Customer Churn Prediction - Standard Application Entrypoint
Run this script to launch the unified FastAPI web service and frontend interface:
    python main.py
"""
import os
import sys
import subprocess
from pathlib import Path

# Add project root to sys.path
BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

# =========================================================================
# VIRTUAL ENVIRONMENT AUTO-DETECTION & FALLBACK
# If dependencies like uvicorn are missing from the active Python interpreter,
# automatically detect and re-launch with the local .venv Python environment.
# =========================================================================
try:
    import uvicorn
    import fastapi
except ModuleNotFoundError:
    venv_win = BASE_DIR / ".venv" / "Scripts" / "python.exe"
    venv_unix = BASE_DIR / ".venv" / "bin" / "python"
    venv_python = venv_win if venv_win.exists() else (venv_unix if venv_unix.exists() else None)

    current_python = Path(sys.executable).resolve()
    if venv_python and current_python != venv_python.resolve():
        print(f"[!] Switching to project virtual environment: {venv_python}")
        try:
            result = subprocess.run([str(venv_python), str(BASE_DIR / "main.py")] + sys.argv[1:])
            sys.exit(result.returncode)
        except Exception as e:
            print(f"Error launching virtual environment: {e}")

    # If .venv does not exist or relaunch failed, print clear instructions
    print("\n" + "=" * 70)
    print(" ERROR: Required packages (such as 'uvicorn' or 'fastapi') are missing.")
    print("=" * 70)
    print(" Please activate the project's virtual environment before running:")
    print("   On Windows PowerShell:   .\\.venv\\Scripts\\Activate.ps1")
    print("   On Windows Command Prompt: .\\.venv\\Scripts\\activate.bat")
    print("   On macOS / Linux:        source .venv/bin/activate")
    print("\n Or install the required packages in your current Python:")
    print("   pip install -r requirements.txt")
    print("=" * 70 + "\n")
    sys.exit(1)

import threading
import webbrowser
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
