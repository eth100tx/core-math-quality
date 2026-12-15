"""Package a reviewed unified diff. Never edit or apply the input in place."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("base", "scope", "upstream", "tested", "limits", "evidence", "status")
SEPARATOR = b"\n=== Unified diff ===\n"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def package(data, info):
    for name in FIELDS:
        value = info[name]
        if not isinstance(value, str) or not value.strip() or not value.isprintable():
            raise ValueError("Expected a nonempty single line for " + name)
    if (set(info) != set(FIELDS) or not re.fullmatch("[0-9a-f]{40}", info["base"])
            or info["base"] == "0" * 40):
        raise ValueError("Check fields and full upstream commit")
    if not re.fullmatch(
            r"https://github\.com/eth100tx/core-math-quality/(?:tree|blob)/[0-9a-f]{40}/[^\s]+",
            info["evidence"]):
        raise ValueError("Link to immutable workbench evidence")
    if not data.startswith((b"diff --git ", b"--- a/")) or b"\n@@ " not in data:
        raise ValueError("Expected a unified text diff with hunks")
    if b"\r" in data or not data.endswith(b"\n") or SEPARATOR in data:
        raise ValueError("Use LF and a final newline in the raw diff")
    info_text = "\n".join(f"{k}: {info[k]}" for k in FIELDS)
    notice = (ROOT / "LICENSE").read_text(encoding="utf-8").rstrip()
    header = f"""CORE-MATH quality workbench candidate
{info_text}
diff-sha256: {sha(data)}

Check the base in a clean disposable tree. Review before applying.
git apply --check candidate.patch && git apply candidate.patch

Original workbench contributions only (SPDX-License-Identifier: MIT).
Upstream material keeps its existing notices and terms. Preserve those notices.
Git skips this preamble. Retain the notice below with copies or substantial
portions of the original workbench contribution.

{notice}
"""
    return header.encode() + SEPARATOR + data


def check(data):
    head, sep, diff = data.partition(SEPARATOR)
    if not sep:
        raise ValueError("Missing patch notice")
    info = {}
    for line in head.decode().splitlines()[1:1 + len(FIELDS)]:
        key, _, value = line.partition(": ")
        info[key] = value
    if set(info) != set(FIELDS) or package(diff, info) != data:
        raise ValueError("Invalid metadata, notice or diff checksum")
    return diff


def validate_patches(root):
    # Only byte-identical evidence predating this format is exempt.
    old = json.loads((root / "config/legacy-patches.json").read_text(encoding="utf-8"))
    if (root / ".git").exists():
        paths = subprocess.check_output(
            ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=root
        ).decode().split("\0")
    else:
        paths = [p.relative_to(root).as_posix() for p in root.rglob("*")
                 if p.is_file() and p.relative_to(root).parts[0] not in (".work", "atmos")]
    for name in paths:
        if not name.lower().endswith((".patch", ".diff")):
            continue
        path = root / name
        if path.is_symlink() or not path.resolve().is_relative_to(root.resolve()):
            raise ValueError("Unsafe patch path " + name)
        data = path.read_bytes()
        if old.get(name) != sha(data):
            try:
                check(data)
            except ValueError as exc:
                raise ValueError(f"{name}: {exc}") from exc


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("output", type=Path)
    for field in FIELDS:
        parser.add_argument("--" + field, required=True)
    args = vars(parser.parse_args())
    raw = args.pop("raw").read_bytes()
    output = args.pop("output")
    result = package(raw, args)
    if check(result) != raw:
        raise ValueError("Diff changed")
    with output.open("xb") as stream:
        stream.write(result)
    print("Patch SHA-256", sha(result))
