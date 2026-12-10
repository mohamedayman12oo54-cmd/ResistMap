"""Future WP-15 process fixture. Test-only; no model, feature data or predictions."""
import argparse
import json
import sys
from time import sleep

CASES = ("unavailable", "timeout", "nonzero", "malformed", "oversized", "wrong_identity")


def command(case):
    from pathlib import Path

    path = Path(__file__).resolve()
    if case not in CASES:
        raise ValueError("Unknown fixture case")
    if case == "unavailable":
        return [str(path.with_name("missing-test-runner.exe"))]
    return [sys.executable, "-I", "-B", str(path), case]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("case", choices=CASES[1:])
    case = parser.parse_args().case
    if case == "timeout":
        sleep(2)
    elif case == "nonzero":
        sys.exit(7)
    elif case == "malformed":
        sys.stdout.write("{")
    elif case == "oversized":
        sys.stdout.write("x" * 32769)
    elif case == "wrong_identity":
        json.dump({"request_id": "mismatched-test-identity"}, sys.stdout)


if __name__ == "__main__":
    main()
