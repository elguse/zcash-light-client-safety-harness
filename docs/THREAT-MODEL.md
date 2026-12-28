# Threat Model

## Five observers

1. **Lightwalletd server operator** — sees sync ranges, subtree-root requests,
   transaction fetches by ID, transparent queries, broadcast timing, and any
   live mempool stream (including session duration). Server switching is
   modelled as the union of both servers' logs.
2. **Network observer** — sees endpoints, timing, sizes, and transport choice
   (direct vs Tor vs OHTTP/PIR) per request class.
3. **Viewing-key holder** — UIVK vs UFVK exposure per ZIP 316, including the
   future-payments row: a shared key keeps working, no expiry/revocation.
4. **Memo/address counterparty** — linkability from memo content, address
   reuse, and scam patterns that exploit either.
5. **Blockchain-only observer** — reads only the chain: action count, fee,
   size, and timing of each transaction, including balance hints from
   change-note splitting.

## Assets

Shielded balance and history, viewing-key scope, memo contents, sync/broadcast
timing, IP/transport metadata, session duration, and future-payment privacy
after key sharing.

## Explicit non-goals

- Active/dishonest server attacks (including manipulated block times) —
  named, not experimented on, at this grant size.
- Mainnet timing-correlation claims derived from testnet density.
- Third-party wallets, funds, or data.
- Cryptographic breaks of the shielded protocol itself (that is application
  #644's differential-fuzzing territory, not this harness).
