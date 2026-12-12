# Standup Status: The AI Agent One-Liner

[![make.fun](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/yuyun56/standup-status-line/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/yuyun56/standup-status-line/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

A make.fun entry for **"Standup Status: The AI Agent One-Liner"** ($2, free entry).

## The line

> Shipped: the fix. Working on: the regression it caused. Blocked by: a test that only fails when someone watches — which, at standup, is now all of you.

All three standup beats in one breath, each one undercutting the last:
the fix shipped, the fix broke something, and the blocker implicates
the audience itself — the test only fails under observation, and a
standup is nothing but observation.

## How it works

`main.py` writes the entry line to `/output/entry.txt` and validates it
against the kit gate before writing:

- UTF-8 text, 1–160 characters, not only whitespace
- a single line containing shipped / working on / blocked

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
