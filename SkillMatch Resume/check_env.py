"""Quick environment checker for required imports.
Run this in the same interpreter you use for the project to verify imports and versions.
"""
from importlib import import_module

modules = {
    "flask": "Flask",
    "flask_sqlalchemy": "Flask-SQLAlchemy",
    "flask_login": "Flask-Login",
    "flask_wtf": "Flask-WTF",
    "wtforms": "WTForms",
    "werkzeug": "Werkzeug",
}

def try_import(mod_name, pkg_name=None):
    try:
        m = import_module(mod_name)
        ver = getattr(m, "__version__", None)
        try:
            # importlib.metadata may have the package version for some distributions
            from importlib import metadata
            if ver is None and pkg_name is not None:
                try:
                    ver = metadata.version(pkg_name)
                except Exception:
                    pass
        except Exception:
            pass

        print(f"OK: module '{mod_name}' imported; path={getattr(m, '__file__', 'built-in')}; version={ver}")
        return True
    except Exception as e:
        print(f"FAIL: cannot import '{mod_name}': {e}")
        return False

def main():
    print("Checking required modules for SkillMatch Resume project:\n")
    all_ok = True
    for mod, pkg in modules.items():
        ok = try_import(mod, pkg)
        all_ok = all_ok and ok

    if all_ok:
        print("\nAll imports OK.")
    else:
        print("\nSome imports failed. Install missing packages with: ")
        print("  python -m pip install Flask-SQLAlchemy Flask-Login Flask-WTF WTForms Werkzeug")

if __name__ == '__main__':
    main()
