# Milestone 1 Protocol (draft for review)

No results are claimed in this document. It defines what will be measured and
how, incorporating community feedback received on the forum through
28 Dec 2026 (anggadzatma, Tom Howard / Zcash Labs, Zkignal). Budget
(US$9,000), milestones, and the 10-week timeline are unchanged.

## Clients and pinning

Primary deep-matrix clients: Zodl Android, Zingo Mobile, Zkool. Every run
records client version/build, SDK version, OS, server endpoint, and transport
(direct / Tor / OHTTP / PIR where applicable).

Milestone 1 mapping (before the matrix is locked):
- Vizor: pinned build, testnet/regtest/custom-server capability, whether it can
  be pointed at controlled endpoints A/B; targeted server-switch/failover
  comparison rows if reachable, otherwise a documented blocker + config audit.
- Cake: documented as Zkool-based; not double-counted as a separate client.
- Servers: reachability of the ZODL server (OHTTP), stardust, and fastz.cash
  (PIR) via ordinary public-testnet wallet use; server-comparison rows where
  reachable, configuration/protocol audit where mainnet/production-only.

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
measurements (e.g. Zkignal's iOS/Swift SDK notes) are cited as theirs and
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
