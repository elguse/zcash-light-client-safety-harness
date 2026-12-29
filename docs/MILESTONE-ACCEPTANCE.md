# Milestone Acceptance Checklist

Budget US$9,000 total, US$0 startup. Unchanged from application #703.

## M1 — Weeks 1–3 — US$2,500
- [ ] Threat model published (five observers, non-goals named).
- [ ] Experiment protocol locked after community feedback.
- [ ] Open step: Zkignal review of the M1 protocol draft offered/completed
      before the protocol is locked (offered forum post #12, accepted #13,
      29 Dec 2026); resulting method changes recorded in `docs/PROTOCOL.md`.
- [ ] Citation/provenance rules in place: prior work cited by link only
      (AGPL-3.0 code not copied into this MIT repository), provenance labels
      (e.g. Zignal build 11, librustzcash 0.26, test chain not mainnet, change-splitting may
      differ by version), "cited prior work" kept separate from harness
      measurements.
- [ ] Harness skeleton + run-record schema + validator public.
- [ ] Client/server mapping: Zodl, Zingo, Zkool pinned (SDK/client/server/
      transport versions recorded per run; Android SDK treated as first
      measurement, prior work source-read only); Vizor mapping and
      failover reachability; Cake/Zkool relationship; ZODL OHTTP, stardust,
      fastz.cash reachability via ordinary testnet wallet use.
- [ ] Controlled testnet wallets prepared; no third-party data.

## M2 — Weeks 4–7 — US$4,000
- [ ] 72-run matrix executed (8 × 3 × 3) plus negative controls, or
      deviations documented per run.
- [ ] Targeted Vizor server-switch/failover rows, or documented blocker.
- [ ] Every run record validates; raw logs hash-committed at run time.
- [ ] Viewing-key truth table incl. future-payments row.
- [ ] Private disclosure first if a significant weakness is found.

## M3 — Weeks 8–10 — US$2,500
- [ ] Public repo complete and reproducible from README.
- [ ] Final English report (CC BY 4.0).
- [ ] Bahasa Indonesia safety summary.
- [ ] Community forum update post.
