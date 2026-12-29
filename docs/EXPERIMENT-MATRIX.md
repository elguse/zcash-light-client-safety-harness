# Experiment Matrix

Target: **8 scenarios × 3 clients × 3 repetitions = 72 runs**, plus negative
controls and targeted Vizor server-switch/failover rows.

Clients: Zodl Android, Zingo Mobile, Zkool. Cake documented as Zkool-based
(not double-counted). Vizor mapped in Milestone 1; targeted failover rows if
testnet/controlled-endpoint reachable, else documented blocker.

## Scenarios

| # | Scenario | Primary observers |
|---|----------|-------------------|
| S1 | Fresh sync from birthday height | server, network |
| S2 | Incremental sync after receiving shielded payment | server, network |
| S3 | Send shielded payment (small balance) | server, network, chain-only |
| S4 | Send shielded payment (single note > 0.4 ZEC) | chain-only, server |
| S5 | Server switch mid-history (union-of-logs) | server (union), network |
| S6 | Tor/private mode vs direct, per request class | network, server |
| S7 | Viewing-key share: UIVK vs UFVK, incl. future payment | key holder |
| S8 | Memo + address-reuse linkability / scam pattern | counterparty, chain-only |

## Per-run recorded fields

See `schema/run-record.schema.json`. Highlights: pinned client/SDK/OS/server/
transport **per request class** (a Tor send with direct sync is never
summarised as "mixed"); request classes separated (range sync, subtree
roots, GetTransaction by txid, transparent queries, broadcast, mempool
stream, GetLightdInfo, latest block, tree state) with timing relative to
payment block and a `vantage` stating which observer each row supports
(observed zero `count: 0, measured: true` is distinct from not measured
`count: null, measured: false`); action count/fee/size per send plus the
pre-send note inventory; mempool stream duration/reconnects; hash
commitments of both the raw and redacted logs, posted with a public date
before analysis.

Android runs pin SDK version, client version/build, server endpoint, and
transport without exception: prior Android SDK work (Zkignal) was
source-reading only, so these runs are first measurements and must be
reproducible against exact versions.

## Cited prior work vs harness results

Comparison tables keep two separate columns:

- **Cited prior work** — external figures with provenance labels (source,
  library version, environment). Example: Zkignal's tx-shape action counts
  (<https://github.com/Zkignal/zignal/tree/main/tools/tx-shape>, cited by
  link only; AGPL-3.0 code is not copied into this MIT repository) come from
  Zignal build 11, librustzcash 0.26, on a test chain, not mainnet, and change-splitting may
  differ between versions.
- **Harness measurements** — only executed runs from this matrix, each with
  pinned versions and a hash-committed raw log.

Cited figures set expectations to check; they are never counted as runs,
merged into harness results, or presented as mainnet measurements.

## Negative controls

- Idle wallet, no payment: baseline request pattern.
- Sync with no new notes in range.
- Viewing key for an empty account.
- Direct transport repeat of a Tor scenario (and vice versa).

## Acceptance of a run

A run counts only if its record validates against the schema, its raw-log
hash commitment was made at run time, its SDK/client/server/transport
versions are pinned, and deviations from protocol are noted in the record
itself.

## Scenario controls (Zkignal draft review, forum post #14)

- **S4**: each repetition starts from a fresh single note; the pre-send
  note inventory (count, notes >= 0.1 ZEC, largest note) is recorded,
  because the first send splits the balance and a repeat from the same
  wallet would not reproduce the action-count effect.
- **S3/S4**: memo presence and recipient count are held constant and
  recorded per run (each extra output adds an action).
- **S6**: `server_log_match.method` records whether the server log was
  matched to the wallet by txid (controlled server) or by timing
  inference (labelled a guess in the report).
