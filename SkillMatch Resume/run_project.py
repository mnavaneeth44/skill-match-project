"""Run helper: verify imports then start the Flask app.

Usage:
  python run_project.py

This script will reuse `check_env.py` to test required imports. If all checks pass,
it imports `app` and starts the Flask server (same as running `python app.py`).
"""
from importlib import import_module
import sys

REQUIRED = [
    ("flask", "Flask"),
    ("flask_sqlalchemy", "Flask-SQLAlchemy"),
    ("flask_login", "Flask-Login"),
    ("flask_wtf", "Flask-WTF"),
    ("wtforms", "WTForms"),
    ("werkzeug", "Werkzeug"),
]

def check_imports():
    missing = []
    for mod, pkg in REQUIRED:
        try:
            import_module(mod)
        except Exception as e:
            missing.append((mod, str(e)))
    return missing

def main():
    print("Verifying required imports...")
    missing = check_imports()
    if missing:
        print("The following imports failed:")
        for mod, err in missing:
            print(f" - {mod}: {err}")
        print("\nInstall missing packages (example):")
        print("  python -m pip install Flask-SQLAlchemy Flask-Login Flask-WTF WTForms Werkzeug")
        sys.exit(1)

    print("All imports OK. Starting app...")
    # Import and run the app (app.py defines 'app')
    try:
        import app
        app.app.run(debug=True)
    except Exception as e:
        print(f"Failed to start app: {e}")
        raise

if __name__ == '__main__':
    main()
