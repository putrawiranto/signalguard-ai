# SignalGuard AI

SignalGuard AI is an original, lightweight Python project for evaluating whether an automated agent should act, wait, or skip under uncertainty.

It is built as a safety-first decision layer for autonomous workflows such as prediction agents, market monitors, daemon operations, and AI-assisted infrastructure tasks.

## Why this project exists

AI agents are useful when they can reason, but dangerous when they act on weak or conflicting signals. SignalGuard AI focuses on a simple principle:

> If confidence is not strong, or if the signals conflict, the safest action is to skip.

## Features

- Survival-first scoring model
- Conflict detection between trend, confirmation, and risk signals
- Dynamic action recommendation: `ACT`, `WAIT`, or `SKIP`
- Human-readable explanation for every decision
- No API keys, no secrets, no external dependencies
- Works as both a Python library and CLI tool

## Quick start

```bash
python3 -m signalguard.cli --trend 0.91 --confirmation 0.88 --risk 0.84 --label "high quality setup"
```

Example output:

```json
{
  "label": "high quality setup",
  "decision": "ACT",
  "confidence": 0.84,
  "size_fraction": 0.35,
  "reason": "All core signals passed threshold; action allowed with capped size."
}
```

## Decision policy

SignalGuard uses a conservative final confidence:

```text
final_confidence = min(trend, confirmation, risk)
```

Rules:

- Below `0.70`: `SKIP`
- `0.70 - 0.84`: `WAIT`
- `0.85+`: `ACT`
- If signals conflict strongly: `SKIP`
- If risk is weak: `SKIP`
- Position size is capped even on high confidence

## Example use cases

- AI agent task gating
- Prediction-market decision safety
- Trading signal filtering
- VPS automation risk checks
- CI/CD deployment confidence checks
- Autonomous daemon action approval

## Project structure

```text
signalguard-ai/
├── signalguard/
│   ├── __init__.py
│   ├── core.py
│   └── cli.py
├── tests/
│   └── test_core.py
├── docs/
│   └── architecture.md
└── README.md
```

## Security notes

This repository intentionally contains no production secrets, no private infrastructure code, no wallet data, and no external credentials. It is a public-safe demonstration project.
