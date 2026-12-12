"""HTLC Builder CLI: hash-time-locked contracts.

Claim path:  receiver signature + preimage of the hash,
             before the timeout.
Refund path: sender signature after the timeout (CLTV).
"""
import argparse
import hashlib
import sys

from htlc_builder.htlc import htlc_script
from htlc_builder.segwit import _convertbits, bech32_encode


def p2wsh_address(script: bytes) -> str:
    program = hashlib.sha256(script).digest()
    return bech32_encode("bc", [0] + _convertbits(
        program, 8, 5))


def main(argv=None):
    parser = argparse.ArgumentParser(prog="htlc-builder")
    parser.add_argument("--preimage-hash", required=True,
                        help="SHA256 of the secret, hex")
    parser.add_argument("--receiver-pubkey", required=True,
                        help="compressed pubkey hex")
    parser.add_argument("--sender-pubkey", required=True,
                        help="compressed pubkey hex")
    parser.add_argument("--timeout", type=int, required=True,
                        help="CLTV timeout: block height "
                             "(<500000000) or unix time")
    args = parser.parse_args(argv)
    try:
        preimage_hash = bytes.fromhex(args.preimage_hash)
        receiver = bytes.fromhex(args.receiver_pubkey)
        sender = bytes.fromhex(args.sender_pubkey)
        assert len(preimage_hash) == 32
        assert len(receiver) == len(sender) == 33
    except (ValueError, AssertionError):
        print("hash must be 32 bytes, pubkeys 33 bytes "
              "compressed, all hex", file=sys.stderr)
        return 1
    script = htlc_script(preimage_hash, receiver, sender,
                         args.timeout)
    print(f"script:  {script.hex()}")
    print(f"address: {p2wsh_address(script)}")
    print("claim witness:  <receiver sig> <preimage> 01 "
          "<script>")
    print("refund witness: <sender sig> 00 <script> "
          f"(locktime >= {args.timeout})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
