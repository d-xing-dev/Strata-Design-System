#!/usr/bin/env python3
"""Check the build's own source for platform-dependent text I/O. Run:  python build/check_source.py

Reports every text-mode `open()` and every `Path.read_text()` / `Path.write_text()` that does
not pass `encoding=`. Exits 1 if it finds any.

Why: Python's default text encoding is the platform's. On Linux and macOS it is UTF-8; on
Windows it is the ANSI code page (cp1252 in Australia). An `open(path, "w")` therefore writes
UTF-8 in the cloud and cp1252 on Dong's machine. Characters cp1252 lacks (→, ≈) crash the
write after the file has been emptied; characters it has (—, ’) are written as single
cp1252 bytes into a page that declares `charset="utf-8"`, which a browser shows as garbage
with no error anywhere. Both happened on 11 Dec 2026 (SR-2). The build is only reproducible
if every text read and write names its encoding.

Binary-mode opens (`"rb"`, `"wb"`) are exempt: they have no encoding.
"""

from __future__ import annotations
import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = sorted([*ROOT.glob("build/*.py"), *ROOT.glob("demo/*.py")])


def _mode(call: ast.Call) -> str | None:
    if len(call.args) >= 2 and isinstance(call.args[1], ast.Constant):
        return str(call.args[1].value)
    for kw in call.keywords:
        if kw.arg == "mode" and isinstance(kw.value, ast.Constant):
            return str(kw.value.value)
    return None if len(call.args) >= 2 or any(k.arg == "mode" for k in call.keywords) else "r"


def _has_encoding(call: ast.Call) -> bool:
    return any(kw.arg == "encoding" for kw in call.keywords)


def findings() -> list[str]:
    out = []
    for path in FILES:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call):
                continue
            f = node.func
            name = f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else ""
            if name == "open" and isinstance(f, ast.Name):
                mode = _mode(node)
                if mode is not None and "b" in mode:
                    continue
                if not _has_encoding(node):
                    out.append(f"{path.relative_to(ROOT)}:{node.lineno}  open(..., {mode or '?'!r}) has no encoding=")
            elif name in ("read_text", "write_text") and not _has_encoding(node):
                out.append(f"{path.relative_to(ROOT)}:{node.lineno}  {name}() has no encoding=")
    return out


if __name__ == "__main__":
    found = findings()
    for line in found:
        print(f"source       FAIL  {line}")
    if found:
        print(f"source       {len(found)} text reads/writes without an encoding -- add encoding=\"utf-8\"")
        sys.exit(1)
    print(f"source       ok -- every text read and write in {len(FILES)} files names its encoding")
