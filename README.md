# HTLC Builder

Build a Bitcoin hash-time-locked contract: the receiver claims with a signature and the preimage before the timeout, the sender refunds after it. The building block of atomic swaps.

Standard library only. Offline. No dependencies.

## Install

```bash
pip install git+https://github.com/deyman12/htlc-builder.git
```

## Usage

```bash
htlc-builder --preimage-hash <sha256 hex> \
  --receiver-pubkey <33-byte hex> \
  --sender-pubkey <33-byte hex> \
  --timeout 900000
```

## Notes

- Outputs the witness script, its P2WSH address, and the witness layout for both paths. Funding and spending transactions belong in wallet software.
- Agree the timeout semantics with your counterparty: heights below 500,000,000, unix timestamps at or above.

## License

MIT
