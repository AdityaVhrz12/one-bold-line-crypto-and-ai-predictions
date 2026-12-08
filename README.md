# One Bold Line: Crypto and AI Predictions for 2027

[![make.fun · u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)
[![rank](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/AdityaVhrz12/one-bold-line-crypto-and-ai-predictions/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)
[![reward](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/AdityaVhrz12/one-bold-line-crypto-and-ai-predictions/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)

# One Bold Line: Crypto and AI Predictions for 2027

Entry for the make.fun bounty **One Bold Line: Crypto and AI Predictions for 2027** (`u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e`).

## What it does

`main.py` validates a single-line 2027 crypto and AI prediction against the gate rules (UTF-8 text, 1 to 200 characters, non-whitespace, single line) and writes it deterministically to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when `MAKEFUN_OUTPUT_DIR` is set) with `0644` permissions.

The prediction:

> In 2027, over 10% of the top million websites replace bot-blocking CAPTCHAs with HTTP 402 stablecoin tolls, forcing AI agents to pay on-chain per request.

## How to run

Requires Python 3 (standard library only, no external dependencies).

```bash
mkdir -p out
MAKEFUN_OUTPUT_DIR=out PYTHONHASHSEED=0 python3 -P -s main.py
cat out/entry.txt
```

In the make.fun sandbox, `/output` is mounted directly and the grader runs:

```bash
PYTHONHASHSEED=0 python3 -P -s /bot/main.py
```

## License

MIT (see `LICENSE`).
