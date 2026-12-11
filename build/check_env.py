#!/usr/bin/env python3
"""Check that this machine can run the full Strata build. Run:  python build/check_env.py

Prints one line per requirement and ends with `environment ok`, or with
`environment NOT ready` and the command that fixes each failure. Exits 1 when not ready.

Why this exists: the production check silently drops to [static] mode when Playwright is
missing, and crashes when Playwright is installed but its browser is not. Both look like a
build problem when they are a machine problem. A handover runs this first, so a failure is
named before anything is changed.

Requirements, and why each one:
  Python 3.10+   build/icons.py annotates ICONS with `str | None` at module level, which
                 Python evaluates at import time; 3.9 and older raise a TypeError.
  playwright     the production check's [full] mode and build/render_check.py.
  Chromium       Playwright's browser; installed separately from the package.
  git            handovers apply patches and commit.
"""

from __future__ import annotations
import shutil
import subprocess
import sys

results: list[tuple[bool, str, str]] = []   # (ok, what, fix)


def record(ok: bool, what: str, fix: str = "") -> None:
    results.append((ok, what, fix))


# 1 · Python version
v = sys.version_info
record(v >= (3, 10), f"python {v.major}.{v.minor}.{v.micro} (need 3.10+)",
       "install Python 3.10 or later from python.org")

# 2 · Playwright package
try:
    import playwright  # noqa: F401
    from playwright.sync_api import sync_playwright
    record(True, "playwright package")
    have_pw = True
except ImportError:
    record(False, "playwright package", "python -m pip install playwright")
    have_pw = False

# 3 · Chromium actually launches (the package can be present without its browser)
if have_pw:
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            version = browser.version
            browser.close()
        record(True, f"chromium {version} launches")
    except Exception as e:  # noqa: BLE001 -- any launch failure means the same fix
        first = str(e).strip().splitlines()[0] if str(e).strip() else type(e).__name__
        record(False, f"chromium does not launch ({first[:90]})",
               "python -m playwright install chromium")
else:
    record(False, "chromium (not checked: playwright missing)",
           "python -m playwright install chromium")

# 4 · git
git = shutil.which("git")
if git:
    out = subprocess.run([git, "--version"], capture_output=True, text=True).stdout.strip()
    record(True, out)
else:
    record(False, "git", "install Git for Windows from git-scm.com")

for ok, what, _ in results:
    print(f"env          {'ok  ' if ok else 'FAIL'}  {what}")
failed = [(what, fix) for ok, what, fix in results if not ok]
if failed:
    print("environment NOT ready")
    for what, fix in failed:
        print(f"  fix: {fix}")
    sys.exit(1)
print("environment ok")
