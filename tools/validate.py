#!/usr/bin/env python3
"""Check every puzzle folder before it gets merged.

    python3 tools/validate.py

Each folder in puzzles/ is one variant at one size and holds:
    meta.json     the details (see CONTRIBUTING.md)
    puzzle.svg    the empty puzzle
    solution.svg  the solved puzzle (optional)

Prints every problem it finds and exits with 1 if there were any.
Warnings are printed too, but don't fail the check.
No packages needed, plain Python 3.
"""
import base64
import json
import re
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUZZLES = ROOT / "puzzles"

REQUIRED = ["slug", "name", "variant", "size", "rules", "tags", "penpa_link", "source"]
OPTIONAL = ["variant_key", "short_link", "answer_key"]
FILES = ["meta.json", "puzzle.svg", "solution.svg"]

SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SIZE = re.compile(r"^(\d)x\1$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
PENPA = re.compile(r"^https://(swaroopg92\.github\.io|logicmastersindia\.com)/penpa-edit/")


def penpa_data(url):
    """The puzzle inside a penpa link: the p= part is deflated text, base64 encoded."""
    match = re.search(r"[?#&]p=([^&]+)", url)
    if not match:
        return None
    p = match.group(1)
    try:
        return zlib.decompress(base64.b64decode(p + "=" * (-len(p) % 4)), -15).decode()
    except (ValueError, zlib.error, UnicodeDecodeError):
        return None


def is_contest_mode(data):
    # penpa writes "comp" on line 10 when the puzzle is saved in contest mode
    lines = data.split("\n")
    return len(lines) > 9 and lines[9] == '"comp"'


def check_answer_key(key, n):
    """{"A": {"row": 4, "digits": "..."}, "B": {"column": 2, "digits": "..."}}

    row / column say where the line is (counted from 1, read left to right or top to bottom).
    They can be left out for grids without plain rows and columns, like hex.
    """
    if not isinstance(key, dict) or not key or set(key) - {"A", "B"}:
        return ["answer_key should have an 'A' and a 'B' entry"]

    problems = []
    allowed = set("123456789"[:n])
    for label, line in key.items():
        if not isinstance(line, dict):
            problems.append(f"answer_key.{label} should look like {{\"row\": 1, \"digits\": \"...\"}}")
            continue
        digits = str(line.get("digits", ""))
        if not digits or set(digits) - allowed:
            problems.append(f"answer_key.{label}.digits should only use digits 1-{n}")
        extra = set(line) - {"row", "column", "digits"}
        if extra:
            problems.append(f"answer_key.{label} has unknown field(s): {', '.join(sorted(extra))}")
        if "row" in line and "column" in line:
            problems.append(f"answer_key.{label} should have a row or a column, not both")
        for where in ("row", "column"):
            if where in line and not (isinstance(line[where], int) and line[where] >= 1):
                problems.append(f"answer_key.{label}.{where} should be a number from 1")
    return problems


def check_folder(folder, known_tags):
    """Returns (problems, warnings) for one puzzle folder."""
    meta_file = folder / "meta.json"
    if not meta_file.is_file():
        return ["meta.json is missing"], []
    try:
        meta = json.loads(meta_file.read_text())
    except json.JSONDecodeError as e:
        return [f"meta.json is not valid JSON: {e}"], []

    missing = [key for key in REQUIRED if not meta.get(key)]
    if missing:
        return [f"'{key}' is missing or empty" for key in missing], []

    problems, warnings = [], []
    for key in meta:
        if key not in REQUIRED and key not in OPTIONAL:
            problems.append(f"unknown field '{key}' (typo?)")

    slug = meta["slug"]
    if slug != folder.name:
        problems.append(f"slug '{slug}' does not match the folder name")
    if not SLUG.match(slug):
        problems.append("slug should be lowercase words joined by '-', e.g. killer-sudoku-9x9")

    size = SIZE.match(meta["size"])
    if not size:
        problems.append(f"size should look like 9x9, got '{meta['size']}'")
    elif not slug.endswith(meta["size"]):
        problems.append(f"slug should end with the size ({meta['size']})")

    if not isinstance(meta["tags"], list):
        problems.append("tags should be a list")
    else:
        for tag in meta["tags"]:
            if tag not in known_tags:
                problems.append(f"unknown tag '{tag}' (see data/tags.json)")

    link = meta["penpa_link"]
    data = penpa_data(link) if PENPA.match(link) else None
    if not PENPA.match(link):
        problems.append("penpa_link should be the full penpa-edit link (https://swaroopg92.github.io/penpa-edit/...)")
    elif data is None:
        problems.append("penpa_link doesn't open a puzzle (is the link complete?)")
    elif not is_contest_mode(data):
        warnings.append("penpa_link is not saved in contest mode")

    if "short_link" in meta and not str(meta["short_link"]).startswith(("https://", "http://")):
        problems.append("short_link should be a full link starting with https://")

    if "answer_key" in meta and size:
        problems += check_answer_key(meta["answer_key"], int(size.group(1)))

    source = meta["source"]
    if not isinstance(source, dict) or set(source) != {"booklet", "date"}:
        problems.append("source should be {\"booklet\": \"...\", \"date\": \"YYYY-MM-DD\"}")
    elif not DATE.match(str(source["date"])):
        problems.append("source.date should be YYYY-MM-DD")

    if not (folder / "puzzle.svg").is_file():
        problems.append("puzzle.svg is missing")
    for f in folder.iterdir():
        if f.name not in FILES:
            problems.append(f"unexpected file '{f.name}' (only {', '.join(FILES)})")
    return problems, warnings


def main():
    known_tags = set(json.loads((ROOT / "data" / "tags.json").read_text())["vocabulary"])
    folders = sorted(p for p in PUZZLES.iterdir() if p.is_dir())

    failed = warned = 0
    for folder in folders:
        problems, warnings = check_folder(folder, known_tags)
        if not problems and not warnings:
            continue
        print(f"\n{folder.relative_to(ROOT)}")
        for p in problems:
            print(f"  - {p}")
        for w in warnings:
            print(f"  ~ warning: {w}")
        failed += bool(problems)
        warned += bool(warnings)

    print()
    if warned:
        print(f"{warned} folder(s) with warnings.")
    if failed:
        print(f"{failed} of {len(folders)} puzzle folders have problems.")
        sys.exit(1)
    print(f"All {len(folders)} puzzle folders pass.")


if __name__ == "__main__":
    main()
