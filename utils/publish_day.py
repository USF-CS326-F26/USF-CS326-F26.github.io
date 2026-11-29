#!/usr/bin/env python3
"""Publish one exercise day's READMEs and talk deck, right after its release.

The site is public, so an exercise's README, and a talk deck built from it,
may go up only once `oslings release` has given it to the class, unless the
instructor chose to post it early (gen_exercises.py's EARLY: Week 15's READMEs
went up Nov 29; this script then switches them to the course repo's copy and
adds the day's deck). Run this at the start of the session, after the release:

    oslings release 49k_exec 50k_file_descriptors --solutions-through 48k_user_mode \\
        --to ~/sync/cs326/oslings-course --push
    ~/.venvs/gdb/bin/python utils/publish_day.py "Dec 1"

From the site repo root, on main. `--dry-run` stages, builds and checks but
neither commits nor pushes, and leaves the generated files in place for a look;
`--no-pull` skips both pulls (for a test against a scratch course copy).

What it does:
  1. `git pull --ff-only` here and in the course repo clone (OSLINGS_COURSE,
     default ~/sync/cs326/oslings-course), so the clone holds what the release
     just pushed.
  2. Stops unless every exercise the schedule releases that day, extra credit
     included, has its README.md in the course repo.
  3. Copies that day's talk deck, if there is one, from the staging folder
     (OSLINGS_TALKS, default ~/sync/cs326/talks/week15, outside every repo)
     into docs/talks/. A deck is named WW-cs326-YYYY-MM-DD-talk-<slug>-slides.html.
  4. Runs gen_exercises.py (README pages and the exercise table) and
     gen_schedule.py (the schedule's "Talk · slides" link).
  5. Builds with `mkdocs build --strict`, then runs check_links.py,
     check_refs.py and check_details.py.
  6. Commits only those generated files and pushes, which deploys the site.
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gen_schedule import sessions, stamp, short  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
COURSE = Path(os.environ.get("OSLINGS_COURSE", "/Users/benson/sync/cs326/oslings-course"))
TALKS_SRC = Path(os.environ.get("OSLINGS_TALKS", "/Users/benson/sync/cs326/talks/week15"))
TALKS = ROOT / "docs/talks"
PY = sys.executable
OUTPUTS = ["docs/assignments/exercises.md", "docs/assignments/exercises",
           "docs/schedule.yml", "docs/talks"]


def run(*cmd, cwd=ROOT):
    print("$", " ".join(str(c) for c in cmd))
    subprocess.run([str(c) for c in cmd], cwd=cwd, check=True)


def find_session(arg):
    for s in sessions():
        if arg in (s["date"], stamp(s["date"])):
            return s
    sys.exit(f"no session on {arg!r}: give it as on the schedule (\"Dec 1\") or as 2026-12-01")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dry = "--dry-run" in sys.argv
    if len(args) != 1:
        sys.exit(__doc__)
    s = find_session(args[0])
    names = s["exercises"] + s["extra"]
    if not names:
        sys.exit(f"{s['date']} releases no exercises")

    if "--no-pull" not in sys.argv:
        if not dry:
            run("git", "pull", "--ff-only")
        run("git", "-C", COURSE, "pull", "--ff-only")

    missing = [n for n in names if not (COURSE / "exercises" / n / "README.md").exists()]
    if missing:
        sys.exit(f"not released yet (no README.md in {COURSE}): {', '.join(missing)}\n"
                 f"run `oslings release` first")

    TALKS.mkdir(parents=True, exist_ok=True)
    decks = sorted(TALKS_SRC.glob(f"*-cs326-{stamp(s['date'])}-*-slides.html")) \
        if TALKS_SRC.is_dir() else []
    for deck in decks:
        shutil.copy2(deck, TALKS / deck.name)
        print(f"talk deck: {deck.name}")
    if not decks:
        print(f"no talk deck for {s['date']} in {TALKS_SRC}")

    run(PY, "utils/gen_exercises.py")
    run(PY, "utils/gen_schedule.py")
    run(PY, "-m", "mkdocs", "build", "--strict")
    for check in ("check_links.py", "check_refs.py", "check_details.py"):
        run(PY, f"utils/{check}")

    if dry:
        print("dry run: nothing committed or pushed")
        return
    present = [p for p in OUTPUTS if (ROOT / p).is_file() or any((ROOT / p).glob("*"))]
    run("git", "add", "--", *present)
    if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ROOT).returncode == 0:
        print("nothing new to publish")
        return
    what = ", ".join(short(n) for n in names)
    run("git", "commit", "-m", f"Publish {s['date']}'s READMEs and talk ({what})")
    run("git", "push")
    print(f"pushed: {s['date']}'s READMEs are live once the deploy finishes")


if __name__ == "__main__":
    main()
