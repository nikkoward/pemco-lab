#!/usr/bin/env python3
"""Summarize repeated warning/error signatures from a text log."""
from __future__ import annotations
import argparse, collections, re
from pathlib import Path

LEVEL = re.compile(r"\b(ERROR|ERR|WARNING|WARN|CRITICAL|FATAL|EXCEPTION|TRACEBACK)\b", re.I)
UUID = re.compile(r"\b[0-9a-f]{8}-[0-9a-f-]{27,}\b", re.I)
HEX = re.compile(r"\b0x[0-9a-f]+\b", re.I)
NUMBER = re.compile(r"\b\d{2,}\b")
SPACE = re.compile(r"\s+")

def normalize(line: str) -> str:
    line = UUID.sub("<uuid>", line)
    line = HEX.sub("<hex>", line)
    line = NUMBER.sub("<n>", line)
    return SPACE.sub(" ", line).strip()[:240]

def scan(path: Path, top: int) -> list[tuple[str, int]]:
    counts = collections.Counter()
    with path.open("r", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if LEVEL.search(line):
                counts[normalize(line)] += 1
    return counts.most_common(top)

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("log", type=Path)
    ap.add_argument("--top", type=int, default=20)
    args = ap.parse_args()
    if not args.log.is_file():
        ap.error("log file not found")
    rows = scan(args.log, max(1, args.top))
    if not rows:
        print("No warning/error signatures found.")
        return 0
    for count, sig in [(c, s) for s, c in rows]:
        print(f"{count:>6}  {sig}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
