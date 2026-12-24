#!/usr/bin/env python3
"""Official Apple release metadata updater (no auto-generated feature claims)."""
from __future__ import annotations
from datetime import datetime, timezone, timedelta
import json
import re
import sys
from pathlib import Path
import requests
from bs4 import BeautifulSoup

SOURCE = "https://developer.apple.com/news/releases/"
DATA = Path(__file__).resolve().parents[1] / "site/data/releases.json"
FAMILIES = {"iOS","iPadOS","macOS","watchOS","tvOS","visionOS","HomeView Software"}
RX = re.compile(
    r"^(?P<family>iOS|iPadOS|macOS|watchOS|tvOS|visionOS|HomeView Software)\s+"
    r"(?P<version>\d+(?:\.\d+){0,3}(?:\s+(?:beta(?:\s+\d+)?(?:\s+v\d+)?|RC(?:\s+\d+)?))?)"
    r"\s*\((?P<build>[A-Za-z0-9]+)\)$", re.I)
DATE_RX = re.compile(r"^[A-Z][a-z]+ \d{1,2}, 20\d{2}$")

def collect(html):
    nodes = [" ".join(x.split()) for x in BeautifulSoup(html, "html.parser").stripped_strings]
    today = datetime.now(timezone.utc).date()
    found = {}
    for i, text in enumerate(nodes):
        match = RX.fullmatch(text)
        if not match:
            continue
        date_text = next((x for x in nodes[i+1:i+12] if DATE_RX.fullmatch(x)), None)
        if not date_text:
            continue
        date = datetime.strptime(date_text, "%B %d, %Y").date()
        if date > today + timedelta(days=1):
            continue
        family, version = match.group("family"), match.group("version")
        kind = "beta" if re.search(r"\bbeta\b|\bRC\b", version, re.I) else "stable"
        entry = {"version": version, "build": match.group("build"), "date": date.isoformat()}
        cur = found.setdefault(family, {}).get(kind)
        if not cur or entry["date"] > cur["date"]:
            found[family][kind] = entry
    return found

def main():
    response = requests.get(SOURCE, timeout=35, headers={"User-Agent":"Mozilla/5.0 (compatible; AppleUpdateNotes/1.0)"})
    response.raise_for_status()
    parsed = collect(response.text)
    required = {"iOS","iPadOS","macOS","watchOS","tvOS","visionOS"}
    if not required.issubset(parsed) or any("stable" not in parsed[k] for k in required):
        raise RuntimeError(f"Apple release HTML unexpected; no changes will be published: {list(parsed)}")
    data = json.loads(DATA.read_text(encoding="utf-8"))
    if "devices" not in data:
        raise RuntimeError("Invalid release JSON structure")
    changed = False
    for item in data["devices"]:
        if item.get("manual") or item["os"] not in parsed:
            continue
        for kind in ("stable", "beta"):
            new = parsed[item["os"]].get(kind)
            if new and item.get(kind) != new:
                item[kind] = new
                changed = True
    # Publish the last successful verification day (Korea time), even without a release.
    checked = datetime.now(timezone(timedelta(hours=9))).date().isoformat()
    if data.get("last_checked") != checked or changed:
        data["last_checked"] = checked
        data["source"] = SOURCE
        DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Official release check OK. Changed:", changed)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("ERROR:", e, file=sys.stderr)
        raise SystemExit(1)
