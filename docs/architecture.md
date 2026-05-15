# SignalGuard AI Architecture

```text
Input signals
  ├── trend score
  ├── confirmation score
  └── risk score
        ↓
Validation layer
        ↓
Conflict detector
        ↓
Final confidence = weakest signal
        ↓
Decision policy
  ├── ACT
  ├── WAIT
  └── SKIP
        ↓
Human-readable explanation
```

## Design principles

1. Use the weakest core signal as final confidence.
2. Never average away risk.
3. Block action when evidence conflicts.
4. Prefer skipped opportunities over unsafe automation.
5. Keep public demos free from secrets and production credentials.
