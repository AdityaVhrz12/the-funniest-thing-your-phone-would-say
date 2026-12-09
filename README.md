# The Funniest Thing Your Phone Would Say

[![make.fun · u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/AdityaVhrz12/the-funniest-thing-your-phone-would-say/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/AdityaVhrz12/the-funniest-thing-your-phone-would-say/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

# The Funniest Thing Your Phone Would Say

Entry program for the make.fun competition **The Funniest Thing Your Phone Would Say**.

## What it does

`main.py` writes a single UTF-8 comedy line (1 to 200 characters, in the voice of a phone) to `/output/entry.txt` with mode `0644`. It uses only the Python standard library and produces identical output on every run.

## How to run

Run with the default competition output path (`/output/entry.txt`):

```bash
python3 main.py
```

Or specify a custom output path for local testing:

```bash
python3 main.py --output ./tmp/entry.txt
```

## Validation

Before writing, the program verifies that the line is non-empty, contains no leading/trailing whitespace or line breaks, and fits within the 200-character UTF-8 limit.
