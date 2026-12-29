# Milestone 1 Protocol (draft for review)

No results are claimed in this document. It defines what will be measured and
how, incorporating community feedback received on the forum through
29 Dec 2026 (anggadzatma, Tom Howard / Zcash Labs, Zkignal, incl. the
draft review in forum post #14). Budget
(US$9,000), milestones, and the 10-week timeline are unchanged.

## Clients and pinning

Primary deep-matrix clients: Zodl Android, Zingo Mobile, Zkool. Every run
records client version/build, SDK version, OS, server endpoint, and transport
(direct / Tor / OHTTP / PIR where applicable). Pinning is mandatory, not
optional: a run record without pinned SDK/client/server/transport versions
does not count toward the matrix.

Milestone 1 mapping (before the matrix is locked):
- Vizor: pinned build, testnet/regtest/custom-server capability, whether it can
  be pointed at controlled endpoints A/B; targeted server-switch/failover
  comparison rows if reachable, otherwise a documented blocker + config audit.
- Cake: documented as Zkool-based; not double-counted as a separate client.
- Servers: reachability of the ZODL server (OHTTP), stardust, and fastz.cash
  (PIR) via ordinary public-testnet wallet use; server-comparison rows where
  reachable, configuration/protocol audit where mainnet/production-only.

## Citation and provenance rules (Zkignal, 29 Dec 2026)

- Zkignal's tx-shape test is cited **by link only**:
  <https://github.com/Zkignal/zignal/tree/main/tools/tx-shape>. Their code is
  AGPL-3.0; this harness is MIT. No Zkignal code is copied into this
  repository. Their numbers and method may be referenced with attribution.
- Every cited figure carries an explicit provenance label: source, library
  version, and environment. In particular, Zkignal's action counts come from
  **Zignal build 11, librustzcash 0.26, on a test chain, not mainnet**, and change-splitting
  behaviour may differ between librustzcash versions — so cited action counts
  are a prior expectation to check, never a mainnet fact.
- Results tables keep two separate columns: **"cited prior work"** (external
  figures with provenance labels) and **this harness's own measurements**
  (executed runs only). The two are never merged, averaged, or presented as
  one dataset.
- Android SDK: Zkignal's Android SDK work was source-reading only, so this
  harness would be the **first to measure** that behaviour. Android runs pin
  SDK version, client version/build, server endpoint, and transport, and are
  reported as first measurements, not as confirmations of prior measurements.

## Open review step

Zkignal offered to review this Milestone 1 protocol draft before Milestone 1
is locked (forum post #12, 29 Dec 2026; accepted in post #13). This is an
open step: the draft stays open for that review, and any resulting method
changes are recorded here before the protocol is locked. Budget, milestones,
and timeline are unchanged by this step.

## Feedback incorporated

### Server switching (anggadzatma)
Switching servers mid-history is a first-class scenario: the union of two
servers' logs is treated as one adversary view. Runs record what each server
could see before/after the switch and what the union reveals.

### Follow-up lookups (anggadzatma)
Post-detection follow-up lookups are recorded separately from range sync, with
timing relative to the payment block: `GetTransaction` by txid and transparent
balance/UTXO queries are logged as distinct request classes.

### Viewing-key future payments (anggadzatma)
The viewing-key truth table includes a "future payments" row: a shared
UFVK/UIVK keeps working for later payments; there is no expiry or revocation.
ZIP 316 UIVK vs UFVK exposure is distinguished.

### Hash-commit raw logs (anggadzatma)
Raw logs are hash-committed at run time (see `EVIDENCE.md`) so published
summaries can be checked against commitments made before analysis.

### Blockchain-only observer (Zkignal)
A fifth observer who only reads the chain. For each send, record action
count, fee, and transaction size, including a small-balance case and a
single-note balance above 0.4 ZEC where testnet conditions allow, because
change-note splitting can make action count hint at balance. External
measurements (e.g. Zkignal's iOS/Swift SDK notes and tx-shape test) are cited
as theirs, with provenance labels per the citation rules above, and
distinguished from what this harness independently verifies.

### Tor per request type (Zkignal)
Private/Tor mode is reported per request class, never as one wallet-level
row: sync/block download, subtree roots, transaction fetch by ID,
broadcast/send, and mempool stream are measured separately, direct vs Tor.

### Mempool stream (Zkignal)
Any live mempool stream is logged separately: connection duration, reconnects,
and idle behaviour, because session duration itself is metadata.

### Testnet limitation (Zkignal)
Testnet traffic density is stated explicitly; timing-correlation results from
testnet are not presented as mainnet-equivalent.

### Dishonest server (Zkignal)
A lying/active server (including server-supplied block times) is named in the
threat model as an explicit non-goal for this grant size.

## Safety rules

Own wallets only, testnet-first, no third-party data. If a significant
weakness is found, private disclosure to the relevant team precedes any
publication. No mainnet funds are put at risk by the protocol.

### Draft-review fixes (Zkignal, forum post #14, 29 Dec 2026)

Zkignal read the draft at commit `b0a4e0a` and raised eight points; all are
folded into the schema, validator, and this protocol. None adds runs to
the 72.

Evidence format:
- **Transport is recorded per request class**, not per run, so a wallet
  that sends over Tor but syncs directly is never summarised as "mixed".
  The run-level `transport` field is a summary only; the per-class value
  is authoritative.
- **Vantage per row**: every request-class row states which observer it
  supports (`server_log`, `packet_capture`, `chain`, `client_log`). A
  server log cannot show what a network observer sees, and vice versa.
  `count: 0` with `measured: true` means observed zero;
  `count: null` with `measured: false` means not measured. The two are
  never conflated.
- **First-class request classes** for `GetLightdInfo`, latest-block, and
  tree-state requests (`get_lightd_info`, `latest_block`, `tree_state`)
  instead of burying them in "other" — they show when an app opens and
  where a wallet starts.
- **The validator enforces the protocol's own rules**: S3/S4 records
  without action count, fee, size, memo/recipient settings, or the
  pre-send note inventory fail; `sdk_version: "unknown"` is rejected;
  a mistyped `synthetic` value is an error in CSV **and** JSON, never
  silently read as a measured record; S4 requires
  `largest_note_zat` > 0.4 ZEC; `sdk_version` "not exposed" is
  rejected like "unknown" — such a run is a smoke test, not a matrix
  measurement (Zkignal, forum post #18).

Scenarios:
- **S4 records the note inventory before the send** (note count, how
  many notes are >= 0.1 ZEC, largest note), not only the balance. Cited
  prior work (Zignal build 11, librustzcash 0.26, test chain): one note of
  0.2 ZEC gives 2 actions, 0.25 -> 3, 0.35 -> 4, 0.5 -> 5, and four
  notes of 0.2 give 2 again. The first send splits the balance, so
  each of the three S4 repetitions starts from a **fresh single note**
  (`fresh_single_note: true`, validator-enforced).
- **S3/S4 hold memo presence and recipient count constant** (recorded
  per run); each extra output adds an action and would hide the effect
  being measured.
- **S6 records how the server log was matched to the wallet**
  (`server_log_match.method`): by txid with a controlled server, or
  `timing_inference` where the link is a timing guess — labelled as
  such in the report, never presented as identification.

Hash commitment:
- **Hashes first, alone**: `raw_log_sha256` (hashed before redaction)
  and `redacted_log_sha256` are pushed in their own commit — before
  the log, record, or results — recorded as `hash_commit_ref`, so the
  public date proves precedence. Equal raw/redacted hashes are
  rejected by the validator. A raw
  hash alone cannot be checked against the redacted log readers see,
  and a redaction list alone does not prove nothing else changed; the
  earlier "verify via the redaction list" wording is corrected in
  `EVIDENCE.md`.

The synthetic S3 sample now uses realistic magnitudes for a 2-action
send (fee 2,000 zatoshis, 9,166 bytes) so a wrong record stands out;
it remains synthetic and claims no measurement.
