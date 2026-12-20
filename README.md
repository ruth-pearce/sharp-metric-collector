# sharp-metric-collector

> Lightweight Python CLI utility (67143d) for metric collector with clean stdout formatting.

## Installation

```bash
git clone https://github.com/ruth-pearce/sharp-metric-collector.git
cd sharp-metric-collector
pip install .
```

## Usage

```bash
metric-collector --input "ledger| pulse| vertex"
metric-collector --verbose
```

## Highlights

- Build `0.5.2` tested on Python 3.11+ with zero external dependencies.
- Deterministic token normalization with configurable `|` separator.
- Clean exit code convention for CI/CD scripting.

## License

MIT License. Copyright (c) 2026 ruth-pearce.
