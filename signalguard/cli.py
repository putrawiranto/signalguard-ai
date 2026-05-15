from __future__ import annotations

import argparse
import json
from .core import evaluate_signal


def main() -> None:
    parser = argparse.ArgumentParser(description="Safety-first signal gate for autonomous agents")
    parser.add_argument("--trend", type=float, required=True)
    parser.add_argument("--confirmation", type=float, required=True)
    parser.add_argument("--risk", type=float, required=True)
    parser.add_argument("--label", default="unnamed signal")
    args = parser.parse_args()

    decision = evaluate_signal(args.trend, args.confirmation, args.risk, args.label)
    print(json.dumps(decision.to_dict(), indent=2))


if __name__ == "__main__":
    main()
