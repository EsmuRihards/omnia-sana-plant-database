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
Loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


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


def _at_head(rels):
    """{path: text at HEAD} for many files in one git call (one `git show` per file
    made a commit that touches all 189 plants take minutes)."""
    r = subprocess.run(["git", "-C", ROOT, "cat-file", "--batch"], capture_output=True,
                       input="".join(f"HEAD:{x}\n" for x in rels).encode("utf-8"))
    out, buf, i = {}, r.stdout, 0
    for rel in rels:
        nl = buf.index(b"\n", i)
        head = buf[i:nl].split()
        i = nl + 1
        if head[-1] == b"missing":
            continue
        size = int(head[2])
        out[rel] = buf[i:i + size].decode("utf-8", "replace")
        i += size + 1
    return out


def stale():
    """[(path, old_date)] for plants edited since HEAD with an unchanged date.
    Empty when git is unavailable, and in CI, where HEAD already is the pushed commit."""
    changed = _git("diff", "--name-only", "HEAD", "--", "plants") or ""
    rels = [r for r in changed.splitlines() if r.endswith(".yaml") and os.path.exists(os.path.join(ROOT, r))]
    if not rels:
        return []
    today, out = datetime.date.today().isoformat(), []
    day = lambda text: (LINE.search(text) or [""])[0].split(":", 1)[-1].strip().strip("'\"")
    for rel, before in _at_head(rels).items():  # a new plant has no HEAD version; required fields cover it
        path = os.path.join(ROOT, rel)
        with open(path, encoding="utf-8") as f:
            now = f.read()
        old_day, new_day = day(before), day(now)
        if new_day > old_day or new_day == today:
            continue  # the date already moved: nothing to compare
        if public_view(yaml.load(before, Loader=Loader)) != public_view(yaml.load(now, Loader=Loader)):
            out.append((path, old_day))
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
