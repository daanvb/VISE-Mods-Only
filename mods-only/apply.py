#!/usr/bin/env python3
"""Apply reviewed mods-only entry-point restrictions to an upstream checkout.

Fail closed on upstream source changes. Review and update the audited object IDs
and replacement bodies together; never change the IDs just to get a green build.
"""
import argparse
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
REVIEWED = json.loads((HERE / "reviewed.json").read_text(encoding="utf-8"))
PATCHES = json.loads((HERE / "patches.json").read_text(encoding="utf-8"))
RUNTIME_PATCHES = json.loads((HERE / "runtime-patches.json").read_text(encoding="utf-8"))

def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()

def transform(text, replacements):
    for signature, body in replacements.items():
        if text.count(signature) != 1:
            raise ValueError(f"Unexpected number of matches: {signature}")
        start = text.index(signature)
        end = text.index("\n}", start) + 2
        text = text[:start] + signature + "\n" + body + "\n}" + text[end:]
    return text

def apply(root):
    if git(root, "status", "--porcelain", "--untracked-files=all"):
        raise SystemExit("Upstream checkout is not clean; refusing to patch.")
    for path, expected in REVIEWED.items():
        actual = git(root, "rev-parse", f"HEAD:{path}")
        if actual != expected:
            raise SystemExit(f"REVIEW REQUIRED: {path}: expected {expected}, got {actual}. No build.")
    # Calculate every replacement before writing any file.
    changes = {}
    for filename, replacements in PATCHES.items():
        path = root / "plugins/vise-menu/src" / filename
        changes[path] = transform(path.read_text(encoding="utf-8"), replacements)
    # Runtime substitutions are exact, unique anchors within audited paths only.
    for filename, replacements in RUNTIME_PATCHES.items():
        relative = Path(filename)
        if relative.is_absolute() or ".." in relative.parts or not any(
                filename == guarded or filename.startswith(guarded + "/") for guarded in REVIEWED):
            raise ValueError(f"Runtime substitution outside reviewed source: {filename}")
        path = root / filename
        if path in changes:
            raise ValueError(f"Duplicate patch path: {filename}")
        content = path.read_text(encoding="utf-8")
        for original, replacement in replacements.items():
            if content.count(original) != 1:
                raise ValueError(f"Unexpected number of runtime anchor matches: {filename}")
            content = content.replace(original, replacement, 1)
        changes[path] = content
    for path, content in changes.items():
        path.write_text(content, encoding="utf-8", newline="\n")
    print("Applied mods-only menu restrictions to " + git(root, "rev-parse", "HEAD"))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("upstream", type=Path)
    args = parser.parse_args()
    apply(args.upstream.resolve())
