import ast
import glob

def test_no_deprecated_charge_create():
    targets = [
        path for path in sorted(glob.glob("**/*.py", recursive=True))
        if not path.startswith("test_") and path != "mend_api.py" and path != "watch_releases.py"
    ]
    assert targets, "No target Python files found!"

    for path in targets:
        with open(path, "r", encoding="utf-8") as f:
            source = f.read()
        ast.parse(source)
        assert "Charge.create" not in source, f"Deprecated Charge.create() still in {path}"
        assert "PaymentIntent.create" in source, f"Expected PaymentIntent.create() in {path}"
