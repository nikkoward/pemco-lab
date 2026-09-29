#!/usr/bin/env python3
"""Build a deterministic follow-up queue from a lead CSV.

Public demo only: no messaging APIs, no customer data, no AI dependency.
"""
from __future__ import annotations
import argparse, csv, datetime as dt
from pathlib import Path

PRIORITY = {"new": 4, "quote_sent": 5, "waiting": 3, "no_show": 6, "won": 0, "lost": 0}

def parse_date(s: str) -> dt.date:
    return dt.date.fromisoformat(s)

def score(row: dict[str, str], today: dt.date) -> tuple[int, int]:
    status = row.get("status", "new").strip().lower()
    if status in {"won", "lost"}:
        return (0, 0)
    last = parse_date(row["last_contact"])
    days = max(0, (today - last).days)
    return (PRIORITY.get(status, 2) + min(days, 10), days)

def next_action(status: str, days: int) -> str:
    status = status.lower()
    if status == "no_show": return "Offer a simple reschedule and confirm preferred time"
    if status == "quote_sent": return "Ask whether the quote was reviewed and identify blocker"
    if status == "waiting": return "Send concise follow-up with one clear next step"
    return "Qualify need and propose the next concrete action"

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("csv_file", type=Path)
    ap.add_argument("--today", type=parse_date, default=dt.date.today())
    args = ap.parse_args()
    with args.csv_file.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    queue=[]
    for row in rows:
        points, days = score(row, args.today)
        if points:
            queue.append((points, days, row))
    queue.sort(key=lambda x: (-x[0], -x[1], x[2].get("lead_id", "")))
    print("priority\tlead_id\tstatus\tdays_since_contact\tnext_action")
    for points, days, row in queue:
        print(f"{points}\t{row['lead_id']}\t{row['status']}\t{days}\t{next_action(row['status'], days)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
