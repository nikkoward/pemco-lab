#!/usr/bin/env python3
"""Create a local intent receipt before a consequential write."""
from __future__ import annotations
import argparse, datetime as dt, hashlib, json, uuid
from pathlib import Path

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--operation", required=True)
    ap.add_argument("--target", required=True)
    ap.add_argument("--payload", default="{}", help="JSON payload")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    payload = json.loads(a.payload)
    canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    receipt = {
        "receipt_id": str(uuid.uuid4()),
        "created_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "operation": a.operation,
        "target": a.target,
        "payload_sha256": hashlib.sha256(canonical.encode()).hexdigest(),
        "status": "prepared",
    }
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(a.out)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
