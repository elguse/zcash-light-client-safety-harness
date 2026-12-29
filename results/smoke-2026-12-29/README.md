# Smoke run 2026-12-29 — CONTROL, not a measurement result

Explicit label: **smoke/control run only**. This is execution proof that a
real client runs against testnet; it is **not** a matrix measurement, not
one of the 72 planned runs, and claims no finding.

## What ran

- Client: Zkool `zkool_graphql` headless, official release `zkool-v6.42.0`
  (prebuilt x86_64 binary, sha256
  `305931d46388a53eeeb9bb3387f7a4e572de3921e78536bc0b724945f66ec90d`).
  GraphQL apiVersion 1.0; the librustzcash version inside the binary is
  not exposed and is recorded as such in the run record.
- Server: `https://testnet.zec.rocks:443` (lightwalletd testnet).
  Transport per request class: direct (no Tor/OHTTP/PIR).
- Throwaway testnet account (coin=1) created locally, birth height rounded
  by the client to 4,800,000, synchronized to tip 4,800,655 in 6.62 s;
  second incremental sync 1.36 s; balance 0. **No send was performed**,
  no mainnet funds, seed never requested or logged, address redacted to
  a prefix in the log. Binary and throwaway database deleted after the run.
- Started 2026-12-29T15:07:09Z.

## Limits (read before citing)

- Vantage is **client-side observation only** (`client_log`): no server
  log, no packet capture.
- Request-class counts are **client-operation counts**
  (`latest_block` = currentHeight x2, `range_sync` = synchronizeAccount
  x2), not RPC/packet-level counts. Classes the client may have issued
  internally during sync are recorded as **not measured**
  (`count=null, measured=false`), never as observed zero. The single
  observed zero is `broadcast` (no send performed).
- Birth was pinned near the tip; this was not a full-history sync.

## Files and hash-commit

- `run-record.json` — schema-current record (`synthetic=false`,
  scenario `CONTROL`), validated with `tools/validate_run_records.py`.
- `raw-log-redacted.txt` — redacted raw log.
- Raw log sha256:
  `81c9052860d68d24f4b619fb167bd34a5512703a477010533d607faead5493c3`
- Redacted log sha256:
  `81c9052860d68d24f4b619fb167bd34a5512703a477010533d607faead5493c3`

  The two hashes are identical because the published file is the redacted
  log itself, whose hash was committed at run time; no unredacted log is
  published (redaction was limited to truncating the testnet address to a
  prefix before hashing).
- Public timestamp: the commit that adds this directory.
