# app/__init__.py
# Re-export the main objects from app/app.py so `import app` exposes them.
# This keeps imports simple for tests, WSGI hosts, and other tooling.

try:
    # Prefer explicit exports where possible
    from .app import app, server, df, DEFAULT_YEAR  # noqa: F401
except Exception:
    # Fallback: import everything (keeps compatibility with older versions)
    from .app import *  # noqa: F401,F403
