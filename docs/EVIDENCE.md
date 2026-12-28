# Evidence, Redaction, and Hash-Commit Format

## Hash commitment

At run time, before analysis, the raw log file is hashed:

```
sha256(raw_log_bytes) -> recorded as raw_log_sha256 in the run record
```

The commitment is published with the run record. Raw logs themselves are
published redacted (below); anyone can verify the redacted log's provenance
chain via the commitment plus the redaction manifest.

## Redaction rules

Redact before publication: IP addresses, device identifiers, seed material
(never logged), viewing keys (never logged in full), personal memos, and
exact testnet addresses not needed for reproduction. Keep: request classes,
timings, counts, sizes, client/SDK versions, server identity, transport.

Each redaction is listed in a manifest: field, reason, and whether the
original value affects any published claim (it must not).

## Record integrity

- One JSON record per run, validated by `tools/validate_run_records.py`.
- Synthetic examples are labelled `"synthetic": true` and must never be
  presented as measurements.
- Corrections after publication are appended, never silently edited.
