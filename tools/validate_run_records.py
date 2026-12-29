#!/usr/bin/env python3
"""Validate harness run records (JSON array/object or CSV) locally.

No network, no dependencies. Enforces the protocol's own rules, not just
field presence (Zkignal review, forum post #14, 29 Dec 2026):
- transport and vantage are recorded per request class, not per run;
- count=0 means observed zero (measured=true); not measured is count=null;
- S3/S4 sends must carry action count, fee, size, memo/recipient settings,
  and the pre-send note inventory;
- S6 records how the server log was matched to the wallet;
- sdk_version "unknown" is rejected (versions are pinned or the run
  does not count);
- `synthetic` must be a real boolean (JSON) or exactly true/false
  (CSV) -- a mistyped value is an error in either format, never
  silently read as a measured record;
- S4 requires largest_note_zat > 0.4 ZEC (40,000,000 zat), so the
  change-splitting effect the scenario exists to measure can occur;
- sdk_version "unknown"/"not exposed" (any spelling) is rejected for
  measured records: a run whose SDK version cannot be pinned counts
  as a smoke test only, never as a matrix measurement;
- raw_log_sha256 must differ from redacted_log_sha256 on measured
  records: the raw log is hashed before redaction, so equal hashes
  mean there is no raw hash (Zkignal review, forum post #18);
- both raw and redacted log hashes are committed, with a public dated
  reference posted before analysis.
Synthetic records are reported as such, never as results.
"""
import csv
import json
import re
import sys

REQUIRED = ["run_id", "synthetic", "scenario", "client", "client_version",
            "sdk_version", "os", "server", "started_at",
            "request_classes", "raw_log_sha256", "redacted_log_sha256",
            "hash_commit_ref"]
SCENARIOS = {"S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "CONTROL"}
TRANSPORTS = {"direct", "tor", "ohttp", "pir", "mixed", "unknown"}
CLASS_TRANSPORTS = {"direct", "tor", "ohttp", "pir", "unknown"}
VANTAGES = {"server_log", "packet_capture", "chain", "client_log"}
CLASSES = {"range_sync", "subtree_roots", "get_transaction",
           "transparent_query", "broadcast", "mempool_stream",
           "get_lightd_info", "latest_block", "tree_state", "other"}
SHA256 = re.compile(r"^[0-9a-f]{64}$")


def _json_cell(value, where, field, errors):
    if isinstance(value, str) and value.strip():
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            errors.append(f"{where}: {field} cell is not valid JSON")
            return None
    return value or None


def check(rec, where, errors):
    for field in REQUIRED:
        if field not in rec or rec[field] in ("", None):
            errors.append(f"{where}: missing required field {field}")
    if rec.get("scenario") not in SCENARIOS:
        errors.append(f"{where}: bad scenario {rec.get('scenario')!r}")
    if "transport" in rec and rec["transport"] not in TRANSPORTS:
        errors.append(f"{where}: bad transport {rec.get('transport')!r}")
    if not isinstance(rec.get("synthetic"), bool):
        errors.append(f"{where}: synthetic must be true or false, "
                      f"got {rec.get('synthetic')!r}")
    sdk = str(rec.get("sdk_version", ""))
    if sdk.strip().lower().replace("_", " ").replace("-", " ") in (
            "unknown", "not exposed", "not visible", "n/a", "na", "none"):
        errors.append(f"{where}: sdk_version {sdk!r} rejected; pin the "
                      f"version or count the run as smoke only")
    if rec.get("synthetic") is False and rec.get("raw_log_sha256") \
            and rec.get("raw_log_sha256") == rec.get("redacted_log_sha256"):
        errors.append(f"{where}: raw and redacted hashes are identical; "
                      f"hash the raw log before redacting it")
    if rec.get("synthetic") is not True and sdk.upper() == "SYNTHETIC":
        errors.append(f"{where}: measured record with SYNTHETIC sdk_version")
    for field in ("raw_log_sha256", "redacted_log_sha256"):
        if not SHA256.match(str(rec.get(field, ""))):
            errors.append(f"{where}: {field} is not 64 lowercase hex")

    rc = _json_cell(rec.get("request_classes"), where, "request_classes", errors)
    if rc is not None:
        if not isinstance(rc, list):
            errors.append(f"{where}: request_classes must be a list")
        else:
            for i, item in enumerate(rc):
                at = f"{where}: request_classes[{i}]"
                if item.get("class") not in CLASSES:
                    errors.append(f"{at} bad class {item.get('class')!r}")
                if item.get("transport") not in CLASS_TRANSPORTS:
                    errors.append(f"{at} transport must be per request class")
                if item.get("vantage") not in VANTAGES:
                    errors.append(f"{at} vantage required "
                                  f"(server_log/packet_capture/chain/client_log)")
                measured, count = item.get("measured"), item.get("count")
                if measured is True:
                    if not isinstance(count, int) or isinstance(count, bool) or count < 0:
                        errors.append(f"{at} measured=true needs integer count >= 0")
                elif measured is False:
                    if count is not None:
                        errors.append(f"{at} measured=false needs count=null "
                                      f"(not measured is not observed zero)")
                else:
                    errors.append(f"{at} measured must be true or false")

    send = _json_cell(rec.get("send"), where, "send", errors)
    if rec.get("scenario") in ("S3", "S4"):
        if not isinstance(send, dict):
            errors.append(f"{where}: {rec['scenario']} requires a send block")
        else:
            for field in ("action_count", "fee_zat", "size_bytes"):
                if not isinstance(send.get(field), int) or send[field] < 0:
                    errors.append(f"{where}: send.{field} required (integer >= 0)")
            if not isinstance(send.get("memo_present"), bool):
                errors.append(f"{where}: send.memo_present required "
                              f"(held constant across S3/S4)")
            if not isinstance(send.get("recipient_count"), int) \
                    or send["recipient_count"] < 1:
                errors.append(f"{where}: send.recipient_count required >= 1 "
                              f"(held constant across S3/S4)")
            notes = send.get("pre_send_notes")
            if not isinstance(notes, dict):
                errors.append(f"{where}: send.pre_send_notes required")
            else:
                for field in ("note_count", "notes_ge_0_1_zec"):
                    if not isinstance(notes.get(field), int) or notes[field] < 0:
                        errors.append(f"{where}: pre_send_notes.{field} required")
            if rec["scenario"] == "S4" and isinstance(notes, dict):
                largest = notes.get("largest_note_zat")
                if not isinstance(largest, int) or largest <= 40_000_000:
                    errors.append(f"{where}: S4 requires largest_note_zat "
                                  f"> 40000000 (0.4 ZEC), got {largest!r}")
            if rec["scenario"] == "S4" and isinstance(notes, dict) \
                    and notes.get("fresh_single_note") is not True:
                errors.append(f"{where}: S4 repetition must start from a "
                              f"fresh single note (fresh_single_note=true)")

    if rec.get("scenario") == "S6":
        match = _json_cell(rec.get("server_log_match"), where,
                           "server_log_match", errors)
        if not isinstance(match, dict) \
                or match.get("method") not in ("txid", "timing_inference", "none"):
            errors.append(f"{where}: S6 requires server_log_match.method "
                          f"(txid / timing_inference / none)")


def main(path):
    errors = []
    with open(path, newline="", encoding="utf-8") as fh:
        if path.endswith(".csv"):
            records = list(csv.DictReader(fh))
            for i, rec in enumerate(records):
                raw = str(rec.get("synthetic", "")).strip().lower()
                if raw not in ("true", "false"):
                    errors.append(f"record[{i}] {rec.get('run_id', '?')}: "
                                  f"synthetic must be exactly true/false, "
                                  f"got {rec.get('synthetic')!r}")
                    rec["synthetic"] = None
                else:
                    rec["synthetic"] = raw == "true"
        else:
            data = json.load(fh)
            records = data if isinstance(data, list) else [data]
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
