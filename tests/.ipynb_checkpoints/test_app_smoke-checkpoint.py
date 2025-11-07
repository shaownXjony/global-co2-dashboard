# tests/test_app_smoke.py
import sys
import importlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

app_mod = importlib.import_module("app")

def _looks_like_dash(obj):
    try:
        t = type(obj)
        name = f"{t.__module__}.{t.__name__}".lower()
        if "dash" in name:
            return True
        if "dash" in repr(obj).lower():
            return True
    except Exception:
        return False
    return False

def _looks_like_flask(obj):
    try:
        t = type(obj)
        name = f"{t.__module__}.{t.__name__}".lower()
        if "flask" in name:
            return True
        if "flask" in repr(obj).lower():
            return True
    except Exception:
        return False
    return False

def _find_candidate(module):
    # common names first
    for key in ("app", "application", "server", "dash_app"):
        if hasattr(module, key):
            return key, getattr(module, key)
    # scan attributes for hints
    for name in dir(module):
        if name.startswith("_"):
            continue
        try:
            val = getattr(module, name)
        except Exception:
            continue
        if _looks_like_dash(val) or _looks_like_flask(val):
            return name, val
    return None

def test_dash_app_object_exists():
    found = _find_candidate(app_mod)
    assert found is not None, (
        "No Dash or Flask object detected in module `app`. "
        "Ensure you create `app = Dash(...)` or `server = app.server` at module level."
    )
    name, obj = found
    if _looks_like_dash(obj):
        assert getattr(obj, "layout", None) is not None, f"Found Dash-like object `{name}` but it has no `layout`."
