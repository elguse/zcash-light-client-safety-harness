# S3 smoke send 2026-12-29 — one send, not a matrix measurement

Explicit label: **one S3 smoke send only**. This is execution proof that
the send path works end to end on testnet; it is **not** one of the 72
planned matrix repetitions and not a full measurement result.

## What ran

- Client: Zkool `zkool_graphql` headless, official release `zkool-v6.42.0`
  (prebuilt x86_64 binary, sha256
  `305931d46388a53eeeb9bb3387f7a4e572de3921e78536bc0b724945f66ec90d`).
  GraphQL apiVersion 1.0; the librustzcash version inside the binary is
  not exposed and is recorded as such in the run record.
- Server: `https://testnet.zec.rocks:443` (lightwalletd testnet).
  Transport per request class: direct (no Tor/OHTTP/PIR; VM egress left
  via a sandbox proxy, recorded as a deviation in the run record).
- Two throwaway testnet accounts (coin=1) created locally, birth height
  rounded by the client to 4,800,000. Seed never requested or logged;
  binary and throwaway databases deleted after the run.
- Funding: the first faucet tried (Fauzec public API, no captcha bypass)
  accepted a 1 TAZ claim, but that transaction was only "confirmed" in
  the faucet node's own lagging view (height 4,789,290 vs tip 4,800,702)
  and never became visible to the wallet — recorded as a faucet blocker,
  not as funds. Spendable funds came from the Valar testnet faucet:
  0.125 TAZ, txid
  `aabfffc2c05f2c60e91366b0f4fe22511ad6c440a3e1aca288c5eb82e4601675`,
  received as one ironwood note at height 4,800,703.
- Pre-send note inventory: 1 note, largest 12,500,000 zat,
  notes >= 0.1 ZEC = 1, fresh single note.
- Send: 0.01 TAZ with memo to the second own account, 1 recipient,
  `pay` elapsed 18.63 s, txid
  `585eea601183ad4417aba4c1e43ef33db36d4674fbf0b218843c8e2cc2104137`,
  confirmed at height 4,800,706. Fee 2,000 zat, spends = 1,
  outputs = 2 (0.01 memo + 0.11498 change), action_count = 2,
  size_bytes = 9,166 (raw transaction fetched afterwards via lightwalletd
  GetTransaction). Receiving account got 0.01 TAZ with the memo intact.
- Started 2026-12-29T15:32:35Z. No mainnet funds, no payment.

The 2 actions / 2,000 zat fee / 9,166 bytes are this harness's own
measured values, recorded in their own column; they happen to be
consistent with the cited prior work, which remains cited separately.

## Limits (read before citing)

- Vantage is **client-side observation only** (`client_log`): no server
  log, no packet capture; `server_log_match.method` is `none`.
- Request-class counts cover the send segment only (broadcast x1,
  range_sync x3 for send + confirmation syncs) and are
  **client-operation counts**, not RPC/packet-level counts. Other classes
  are recorded as **not measured** (`count=null, measured=false`), never
  as observed zero.
- One S3 send from a small balance; not S4 (>0.4 ZEC single note), not a
  repetition set, birth near tip.

## Files and hash-commit

- `run-record.json` — schema-current record (`synthetic=false`,
  scenario `S3`), validated with `tools/validate_run_records.py`.
- `raw-log-redacted.txt` — redacted raw log (addresses truncated to
  prefixes).
- Raw log sha256:
  `6b217c34ffcfd05eb3b0f488b5b4682db91dfe4f4d2f214e578c0fd0ed05bf28`
- Redacted log sha256:
  `6dc632b082b4f8cb10a027176c2a0520e09b4935743b1e12c506fc166e203173`
- Public timestamp: the commit that adds this directory. Both hashes are
  published here before any analysis of this run.
