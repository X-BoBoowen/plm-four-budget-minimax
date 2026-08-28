"""Run the frozen floating falsifier; exact proof does not depend on non-hits."""

from __future__ import annotations

import argparse
import json

from dimsel_k0 import heuristic_falsifier


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=320)
    parser.add_argument("--seed", type=int, default=20260813)
    args = parser.parse_args()
    print(json.dumps(heuristic_falsifier(args.samples, args.seed), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
