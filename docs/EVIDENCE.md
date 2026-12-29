# Evidence, Redaction, and Hash-Commit Format

## Hash commitment

At run time, before analysis, both the raw log and the redacted log are
hashed:

```
sha256(raw_log_bytes)      -> raw_log_sha256
sha256(redacted_log_bytes) -> redacted_log_sha256
```

Both hashes are posted somewhere with a public date (a commit is enough)
before analysis, and that reference is recorded as `hash_commit_ref`.
Publishing only the raw hash would not be checkable: readers only ever
see the redacted log, and a redaction manifest alone does not prove
nothing else changed (Zkignal, forum post #14). The redacted hash lets
anyone verify the published log byte-for-byte; the raw hash, committed
before analysis, binds the redaction to the original capture.

## Redaction rules

Redact before publication: IP addresses, device identifiers, seed material
(never logged), viewing keys (never logged in full), personal memos, and
exact testnet addresses not needed for reproduction. Keep: request classes,
timings, counts, sizes, client/SDK versions, server identity, transport.

Each redaction is listed in a manifest: field, reason, and whether the
original value affects any published claim (it must not).

## Citation provenance

External figures are evidence of prior work, not of this harness's results,
and are labelled accordingly:

- Cite by link with attribution; do not copy third-party code into this
  repository. In particular, Zkignal's tx-shape test
  (<https://github.com/Zkignal/zignal/tree/main/tools/tx-shape>) is AGPL-3.0
  and this repository is MIT — link only, numbers/method referenced with
  attribution.
- Every cited figure states its provenance: source, library version, and
  environment. Zkignal's action counts are labelled "librustzcash 0.26, test
  chain (not mainnet); change-splitting may differ between versions"
  wherever they appear.
- Cited prior work and harness measurements appear in separate columns and
  are never merged. A claim in the final report states which column it rests
  on.
- Where no prior measurement exists (e.g. Android SDK behaviour, previously
  source-read only), the report says so and presents the harness run — with
  pinned SDK/client/server/transport versions — as the first measurement.

## Record integrity

- One JSON record per run, validated by `tools/validate_run_records.py`.
- Synthetic examples are labelled `"synthetic": true` and must never be
  presented as measurements.
- Corrections after publication are appended, never silently edited.
