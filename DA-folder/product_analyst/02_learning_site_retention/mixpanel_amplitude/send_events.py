"""Sends events.jsonl to your own Mixpanel or Amplitude project.

Try it first without sending anything:
    python mixpanel_amplitude/send_events.py mixpanel
Then really send (the key stays on your computer, never write it in a file):
    PowerShell:  $env:ANALYTICS_KEY = "your project token or API key"
    python mixpanel_amplitude/send_events.py mixpanel --send
    python mixpanel_amplitude/send_events.py amplitude --send
If your project is in the EU or India data centre, add  --host https://api-eu.mixpanel.com  (or api-in, or
https://api.eu.amplitude.com for Amplitude).
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

import requests

EVENTS = Path(__file__).resolve().parent / "events.jsonl"
HOSTS = {"mixpanel": "https://api.mixpanel.com", "amplitude": "https://api2.amplitude.com"}
BATCH = 2000        # the most that both tools accept in one request
FIXED = {"event", "learner", "time_ms", "id"}


def for_mixpanel(item):
    extra = {k: v for k, v in item.items() if k not in FIXED}
    return {"event": item["event"],
            "properties": {"time": item["time_ms"], "distinct_id": item["learner"], "$insert_id": item["id"], **extra}}


def for_amplitude(item):
    extra = {k: v for k, v in item.items() if k not in FIXED}
    return {"event_type": item["event"], "user_id": item["learner"], "time": item["time_ms"],
            "insert_id": item["id"], "event_properties": extra}


def post(tool, host, key, batch):
    if tool == "mixpanel":
        return requests.post(f"{host}/import", params={"strict": 1}, auth=(key, ""), json=batch, timeout=60)
    return requests.post(f"{host}/batch", json={"api_key": key, "events": batch}, timeout=60)


def send(tool, host, key, batch):
    """Send one batch. Wait and try again only when the tool says it is busy."""
    for attempt in range(6):
        answer = post(tool, host, key, batch)
        if answer.status_code == 200:
            return
        if answer.status_code in (429, 502, 503):
            time.sleep(2 ** attempt)
            continue
        sys.exit(f"The tool refused the events ({answer.status_code}): {answer.text[:300]}")
    sys.exit("The tool stayed busy. Run the same command again later: events already sent are not counted twice.")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("tool", choices=HOSTS)
    p.add_argument("--send", action="store_true", help="really send, instead of only showing an example")
    p.add_argument("--host")
    args = p.parse_args()
    if not EVENTS.exists():
        sys.exit("No events yet. Run: python run_all.py")
    shape = for_mixpanel if args.tool == "mixpanel" else for_amplitude
    items = [shape(json.loads(line)) for line in EVENTS.open(encoding="utf-8")]
    if not args.send:
        print(f"{len(items):,} events are ready for {args.tool}. Nothing was sent. The first one looks like this:")
        print(json.dumps(items[0], indent=2))
        return
    key = os.environ.get("ANALYTICS_KEY")
    if not key:
        sys.exit("Set ANALYTICS_KEY first (see the top of this file).")
    for start in range(0, len(items), BATCH):
        send(args.tool, args.host or HOSTS[args.tool], key, items[start:start + BATCH])
        print(f"Sent {min(start + BATCH, len(items)):,} of {len(items):,}")


if __name__ == "__main__":
    main()
