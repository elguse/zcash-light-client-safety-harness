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

## Repository map

- `docs/PROTOCOL.md` — Milestone 1 experiment protocol, incorporating all
  community feedback received through 28 Dec 2026.
- `docs/THREAT-MODEL.md` — five observer models and explicit non-goals.
- `docs/EXPERIMENT-MATRIX.md` — 8 scenarios × 3 clients × 3 repetitions = 72
  runs, negative controls, targeted Vizor failover rows.
- `docs/EVIDENCE.md` — evidence, redaction, and hash-commit format.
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
safety summary is a Milestone 3 deliverable.

## Honest limitations

Solo researcher, no prior Zcash core contributions, no previous ZCG funding.
Testnet timing results do not automatically carry to mainnet (traffic density
differs). A dishonest/active server is a named non-goal for this grant size.
AI assistance is used for drafting/organisation; every published measurement
will come from executed runs with hash-committed raw logs.
