#!/usr/bin/env python3
"""Publish the pre-made day for today's date, if there is one.

  publish_today.py [--tz Europe/Amsterdam] [--date 2026-12-18]

Looks for gallery/<today>/1.png..5.png. If today has no complete day, falls back to
the most recent complete day before it. Exits 0 and says what it did; exits 1 only if
the gallery has nothing usable.
"""
import argparse, subprocess, sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

def complete(d: Path) -> bool:
    return all((d / f"{i}.png").exists() for i in range(1, 6))

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--tz", default="UTC"); p.add_argument("--date")
    a = p.parse_args()
    today = a.date or datetime.now(ZoneInfo(a.tz)).strftime("%Y-%m-%d")
    days = sorted(d.name for d in Path("gallery").iterdir() if d.is_dir() and complete(d))
    usable = [d for d in days if d <= today]
    if not usable:
        sys.exit("no complete day on or before " + today)
    pick = usable[-1]
    print(("publishing today's pre-made day " if pick == today else f"nothing for {today}; publishing ") + pick)
    subprocess.run([sys.executable, str(Path(__file__).parent / "publish.py"), f"gallery/{pick}", "--tz", a.tz], check=True)

if __name__ == "__main__":
    main()
