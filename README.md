# Zcash Light-Client Metadata and Viewing-Key Safety Harness

**Status: Milestone 1 protocol draft / proof of work. No results are claimed yet.**

This repository is the public working draft for the Zcash Community Grants
application [#703](https://github.com/ZcashCommunityGrants/zcashcommunitygrants/issues/703)
(US$9,000, ~10 weeks, milestone-paid, US$0 startup) and its
[forum announcement](https://forum.zcashcommunity.com/t/grant-application-zcash-light-client-metadata-and-viewing-key-safety-test-harness/60571).

It exists so reviewers can inspect the method before the Milestone 1 protocol
is locked: what will be measured, against which observers, with what evidence
format, and what counts as acceptance. Sample data in `examples/` is
**synthetic** and labelled as such; it demonstrates the record format only.

## What this harness will measure

What lightwalletd servers and network observers can learn from light-client
sync and broadcast, what unified/full viewing keys expose (including future
payments), and memo/address-reuse linkability and scam patterns — using only
the researcher's own wallets, testnet-first, with private disclosure before
publication if a significant weakness is found.

Primary clients: **Zodl Android, Zingo Mobile, Zkool** (version/build/SDK/OS/
server/transport pinned per run). Cake is Zkool-based and is documented in the
mapping, not double-counted as a separate full-matrix client. **Vizor** is
prioritized in the Milestone 1 mapping (open source/configurable, reference
implementation, server failover/switching) with targeted server-switch/failover
comparison rows if testnet/controlled-endpoint reachable.

## Prior work and citation policy

Zkignal's public tx-shape test is cited **by link only**:
<https://github.com/Zkignal/zignal/tree/main/tools/tx-shape>. Their code is
AGPL-3.0 and this repository's code is MIT, so no Zkignal code is copied into
this repository; their numbers and method may be referenced with attribution.

Provenance labels are mandatory wherever prior work is cited (see
`docs/PROTOCOL.md` and `docs/EVIDENCE.md`): Zkignal's action counts come from
**Zignal build 11, librustzcash 0.26, on a test chain, not mainnet**, and change-splitting
behaviour may differ between versions. Cited figures live in a separate
"cited prior work" column and are never merged with this harness's own
measurements.

For the Android SDK, Zkignal's work was source-reading only, so this harness
would be the **first to measure** that behaviour. Every Android run therefore
pins the SDK, client, server, and transport versions it measured.

**Open step:** Zkignal offered to review the Milestone 1 protocol draft
before Milestone 1 is locked (forum, 29 Dec 2026). That review invitation is
recorded here and in `docs/MILESTONE-ACCEPTANCE.md`; the protocol is not
locked until that review window has been offered.

## Repository map

- `docs/PROTOCOL.md` — Milestone 1 experiment protocol, incorporating all
  community feedback received through 29 Dec 2026.
- `docs/THREAT-MODEL.md` — five observer models and explicit non-goals.
- `docs/EXPERIMENT-MATRIX.md` — 8 scenarios × 3 clients × 3 repetitions = 72
  runs, negative controls, targeted Vizor failover rows.
- `docs/EVIDENCE.md` — evidence, redaction, hash-commit, and citation
  provenance format.
- `docs/MILESTONE-ACCEPTANCE.md` — acceptance checklist per milestone.
- `schema/run-record.schema.json` — machine-readable run-record schema.
- `tools/validate_run_records.py` — local validator for run-record JSON/CSV.
- `examples/` — synthetic sample records (no real measurements).

## Quick start (validator)

```bash
python3 tools/validate_run_records.py examples/synthetic-run-records.json
python3 tools/validate_run_records.py examples/synthetic-run-records.csv
```

## Licenses

Code: MIT (see `LICENSE`). Reports/summaries: CC BY 4.0. A Bahasa Indonesia
safety summary is a Milestone 3 deliverable. Third-party work cited by link
(e.g. Zkignal's AGPL-3.0 tx-shape test) remains under its own license and is
not relicensed or copied here.

## Honest limitations

Solo researcher, no prior Zcash core contributions, no previous ZCG funding.
Testnet timing results do not automatically carry to mainnet (traffic density
differs). A dishonest/active server is a named non-goal for this grant size.
AI assistance is used for drafting/organisation; every published measurement
will come from executed runs with hash-committed raw logs.
