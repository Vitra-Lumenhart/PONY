#!/usr/bin/env python3
"""Run an explicitly targeted, read-only instrument census."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pony.cloarks import probe, receipt


class ReceiptParser(argparse.ArgumentParser):
    def error(self, message):
        print(json.dumps(receipt("invalid_arguments"), indent=2, sort_keys=True))
        raise SystemExit(2)


def main():
    parser = ReceiptParser(description=__doc__)
    parser.add_argument("--ssh-alias", required=True)
    parser.add_argument("--expect-hostname", required=True)
    args = parser.parse_args()
    try:
        result = probe(args.ssh_alias, args.expect_hostname)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] == "ready_for_review" else 1


if __name__ == "__main__":
    raise SystemExit(main())
