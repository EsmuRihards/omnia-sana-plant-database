#!/usr/bin/env python3
"""
scripts/stamp_dates.py - keep each plant's `last_updated` true.

`last_updated` is public: it is the "Last updated" line on /plants/{slug}/, the
schema.org `dateModified`, and the sitemap <lastmod> search engines use to decide
when to come back. It was left at 2026-08-14/15 through four months of edits, so
Google kept judging old copies of the pages. validate.py now refuses to pass when a
plant's public content changed and the date did not.

Usage:
  python scripts/stamp_dates.py          # set today's date on every plant whose PUBLIC
                                         # content differs from the last commit
  python scripts/stamp_dates.py --check  # list them, change nothing (exit 1 if any)

Editing only internal_notes, provenance or status does not move the date, and neither
do whitespace or dash-style changes: a newer date must mean a reader would find
something new. Never set the date forward for any other reason.
"""
import datetime, glob, os, re, subprocess, sys
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOT_PUBLIC = {"internal_notes", "last_updated", "provenance", "status"}
LINE = re.compile(r"^last_updated:.*$", re.M)


def public_view(o):
    """The record as a reader can see it, with typographic noise removed."""
    if isinstance(o, dict):
        return {k: public_view(v) for k, v in o.items() if k not in NOT_PUBLIC}
    if isinstance(o, list):
        return [public_view(x) for x in o]
    if isinstance(o, str):
        return re.sub(r"[–—]", "-", re.sub(r"\s+", " ", o)).strip()
    return o


def _git(*args):
    r = subprocess.run(["git", "-C", ROOT, *args], capture_output=True)
    return r.stdout.decode("utf-8", "replace") if r.returncode == 0 else None


def stale():
    """[(path, old_date)] for plants edited since HEAD with an unchanged date.
    Empty when git is unavailable, and in CI, where HEAD already is the pushed commit."""
    changed = _git("diff", "--name-only", "HEAD", "--", "plants")
    out = []
    for rel in (changed or "").splitlines():
        path = os.path.join(ROOT, rel)
        if not rel.endswith(".yaml") or not os.path.exists(path):
            continue
        before = _git("show", f"HEAD:{rel}")
        if not before:
            continue  # new plant: its date is checked by the required-fields rule
        old = yaml.safe_load(before)
        with open(path, encoding="utf-8") as f:
            new = yaml.safe_load(f)
        if public_view(old) != public_view(new) and \
                str(new.get("last_updated")) <= str(old.get("last_updated")) and \
                str(new.get("last_updated")) != datetime.date.today().isoformat():
            out.append((path, str(old.get("last_updated"))))
    return out


def set_date(path, day):
    with open(path, encoding="utf-8", newline="") as f:
        text = f.read()
    new, n = LINE.subn(lambda m: f"last_updated: '{day}'" + ("\r" if m.group(0).endswith("\r") else ""), text)
    if n != 1:
        raise SystemExit(f"{path}: expected one top-level last_updated line, found {n}")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(new)


def main():
    rows = stale()
    if "--check" in sys.argv:
        for p, d in rows:
            print(f"stale date {d}: {os.path.basename(p)}")
        sys.exit(1 if rows else 0)
    today = datetime.date.today().isoformat()
    for p, d in rows:
        set_date(p, today)
        print(f"{os.path.basename(p)}: {d} -> {today}")
    print(f"{len(rows)} plant(s) stamped")


if __name__ == "__main__":
    main()
