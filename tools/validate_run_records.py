#!/usr/bin/env python3
"""Validate harness run records (JSON array/object or CSV) locally.

No network, no dependencies. Checks required fields, enums, and the
hash-commit format. Synthetic records are reported as such, never as results.
"""
import csv
import json
import re
import sys

REQUIRED = ["run_id", "synthetic", "scenario", "client", "client_version",
            "sdk_version", "os", "server", "transport", "started_at",
            "request_classes", "raw_log_sha256"]
SCENARIOS = {"S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "CONTROL"}
TRANSPORTS = {"direct", "tor", "ohttp", "pir", "mixed", "unknown"}
CLASSES = {"range_sync", "subtree_roots", "get_transaction",
           "transparent_query", "broadcast", "mempool_stream", "other"}
SHA256 = re.compile(r"^[0-9a-f]{64}$")


def check(rec, where, errors):
    for field in REQUIRED:
        if field not in rec or rec[field] in ("", None):
            errors.append(f"{where}: missing required field {field}")
    if rec.get("scenario") not in SCENARIOS:
        errors.append(f"{where}: bad scenario {rec.get('scenario')!r}")
    if rec.get("transport") not in TRANSPORTS:
        errors.append(f"{where}: bad transport {rec.get('transport')!r}")
    if not SHA256.match(str(rec.get("raw_log_sha256", ""))):
        errors.append(f"{where}: raw_log_sha256 is not 64 lowercase hex")
    rc = rec.get("request_classes")
    if isinstance(rc, str):  # CSV: JSON-encoded cell
        try:
            rc = json.loads(rc)
        except json.JSONDecodeError:
            errors.append(f"{where}: request_classes cell is not valid JSON")
            rc = None
    if rc is not None:
        if not isinstance(rc, list):
            errors.append(f"{where}: request_classes must be a list")
        else:
            for i, item in enumerate(rc):
                if item.get("class") not in CLASSES:
                    errors.append(f"{where}: request_classes[{i}] bad class")
                if not isinstance(item.get("count"), int) or item["count"] < 0:
                    errors.append(f"{where}: request_classes[{i}] bad count")


def main(path):
    with open(path, newline="", encoding="utf-8") as fh:
        if path.endswith(".csv"):
            records = list(csv.DictReader(fh))
            for rec in records:  # CSV booleans arrive as strings
                rec["synthetic"] = str(rec.get("synthetic", "")).lower() == "true"
        else:
            data = json.load(fh)
            records = data if isinstance(data, list) else [data]
    errors = []
    for i, rec in enumerate(records):
        check(rec, f"record[{i}] {rec.get('run_id', '?')}", errors)
    synthetic = sum(1 for r in records if r.get("synthetic") is True)
    if errors:
        print(f"INVALID: {len(errors)} error(s) in {path}")
        for e in errors:
            print(" -", e)
        return 1
    print(f"OK: {len(records)} record(s) valid in {path} "
          f"({synthetic} synthetic, {len(records) - synthetic} measured)")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
