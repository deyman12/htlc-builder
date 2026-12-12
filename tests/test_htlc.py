import hashlib
import sys
sys.path.insert(0, "src")
from htlc_builder._secp import pubkey_bytes
from htlc_builder.cli import p2wsh_address
from htlc_builder.htlc import (evaluate_claim,
                               evaluate_refund,
                               htlc_script)


def test_script_and_paths():
    preimage = b"atomic secret"
    digest = hashlib.sha256(preimage).digest()
    script = htlc_script(digest, pubkey_bytes(2),
                         pubkey_bytes(3), 900000)
    assert script[0] == 0x63 and script[-1] == 0x68
    assert digest in script
    assert p2wsh_address(script).startswith("bc1q")
    assert evaluate_claim(preimage, digest, 899999,
                          900000, True)
    assert not evaluate_claim(b"wrong", digest, 899999,
                              900000, True)
    assert evaluate_refund(900000, 900000, True)
    assert not evaluate_refund(899999, 900000, True)


if __name__ == "__main__":
    import traceback
    failed = 0
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_") and callable(_fn):
            try:
                _fn()
                print(f"PASS {_name}")
            except Exception:
                failed += 1
                traceback.print_exc()
    raise SystemExit(1 if failed else 0)
