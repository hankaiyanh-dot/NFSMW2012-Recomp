#!/usr/bin/env python3
"""Check an explicitly reviewed source-only staging directory.

Manifest: external UTF-8 JSON object mapping relative POSIX file paths to
lowercase SHA-256 hex digests. Review each file before adding it.
This is an integrity/obvious-exclusion check, NOT a copyright or secret audit.
"""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys

BLOCKED_SUFFIXES = {
    ".iso", ".xex", ".xiso", ".wua", ".xcp", ".apk", ".ipa", ".dmg",
    ".exe", ".dll", ".dylib", ".so", ".a", ".o", ".bin", ".bndl",
    ".zip", ".7z", ".rar", ".gz", ".tar", ".zst", ".pem", ".p12",
    ".pfx", ".key", ".log", ".sav", ".png", ".jpg", ".mp4"
}
BLOCKED_PARTS = {".git", ".env", "node_modules", "__pycache__", "saves", "generated"}
MAX_FILE = 16 * 1024 * 1024

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def safe_name(name):
    p = PurePosixPath(name)
    return (bool(name) and not p.is_absolute() and p.as_posix() == name
            and not any(x in ("", ".", "..") or x.lower() in BLOCKED_PARTS
                        for x in p.parts)
            and "\\" not in name and not any(ord(x) < 32 for x in name)
            and p.suffix.lower() not in BLOCKED_SUFFIXES)

def unique_pairs(pairs):
    obj = {}
    for k, v in pairs:
        if k in obj:
            raise ValueError("duplicate manifest key: " + k)
        obj[k] = v
    return obj

def verify(root, manifest):
    errors = []
    if not isinstance(manifest, dict) or not manifest:
        return ["manifest must be a nonempty path-to-SHA256 object"]
    if not root.is_dir() or root.is_symlink():
        return ["staging root must be a real directory"]
    for name, expected in manifest.items():
        if not safe_name(name) or not isinstance(expected, str) or not re.fullmatch(r"[0-9a-f]{64}", expected):
            errors.append("invalid manifest entry: " + name)
    seen = set()
    folded = set()
    for p in sorted(root.rglob("*")):
        name = p.relative_to(root).as_posix()
        if p.is_symlink():
            errors.append("symlink not allowed: " + name)
            continue
        if not safe_name(name):
            errors.append("blocked path: " + name)
            continue
        if p.is_dir():
            continue
        if not p.is_file():
            errors.append("nonregular file: " + name)
            continue
        seen.add(name)
        if name.casefold() in folded:
            errors.append("case-insensitive path collision: " + name)
        folded.add(name.casefold())
        if name not in manifest:
            errors.append("unreviewed file: " + name)
            continue
        if p.stat().st_size > MAX_FILE:
            errors.append("oversize source file: " + name)
            continue
        raw = p.read_bytes()
        if b"\x00" in raw:
            errors.append("binary content: " + name)
            continue
        try:
            raw.decode("utf-8")
        except UnicodeDecodeError:
            errors.append("non-UTF-8 source: " + name)
            continue
        if digest(p) != manifest[name]:
            errors.append("digest mismatch: " + name)
    for name in sorted(set(manifest) - seen):
        errors.append("missing or blocked reviewed file: " + name)
    return errors

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("stage", type=Path)
    ap.add_argument("manifest", type=Path)
    args = ap.parse_args()
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)
        errors = verify(args.stage, manifest)
    except (OSError, ValueError) as exc:
        errors = [str(exc)]
    if errors:
        for error in errors:
            print("FAIL:", error, file=sys.stderr)
        return 1
    print("PASS: exact reviewed source file set and SHA-256 hashes")
    print("Manual license, provenance and secret review remains required.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
