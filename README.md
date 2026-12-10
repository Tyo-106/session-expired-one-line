# Session Expired — One-Line Entry

[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Tyo-106/session-expired-one-line/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Tyo-106/session-expired-one-line/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

Bounty: https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e

## Overview

A deterministic, Python standard-library-only entry for the make.fun bounty **"Your Session Has Expired: The One-Line Version That Hurts"**. Running `main.py` creates `/output` if needed and writes a single-line UTF-8 rewrite (within the 1–199 character limit) of the expired-session login prompt to `/output/entry.txt`.

## Running

Bounty default (writes to `/output/entry.txt`):

```bash
python3 main.py
```

Local run with a custom output path:

```bash
python3 main.py --output ./output/entry.txt
```

You can also override the target path via the `ENTRY_OUTPUT_PATH` environment variable.

## Testing

```bash
python3 -m unittest -v test_entry.py
```

## License

[MIT](LICENSE)
