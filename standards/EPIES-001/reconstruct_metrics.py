#!/usr/bin/env python3
"""Standalone Metric Reconstructor for EPIES-001-v1.1-RC1 Submission Bundles."""

import json
import sys
from pathlib import Path

from epies_verify import validate_bundle


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: reconstruct_metrics.py <bundle_dir>")
        sys.exit(2)
    res = validate_bundle(Path(sys.argv[1]), min_level="E2")
    print(json.dumps(res, indent=2))
    sys.exit(0 if res["ok"] else 1)


if __name__ == "__main__":
    main()
