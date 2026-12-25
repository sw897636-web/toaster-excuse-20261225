# Toaster Excuse

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076.svg)](https://make.fun/c/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/sw897636-web/toaster-excuse-20261225/rank.svg)](https://make.fun/c/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/sw897636-web/toaster-excuse-20261225/reward.svg)](https://make.fun/c/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)

An entry for the make.fun bounty
[The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast](https://make.fun/c/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076):
one line of English, in the guilty toaster's own first-person voice.

`main.py` (pure Python standard library) writes the line to
`entry.txt` in `MAKEFUN_OUTPUT_DIR`, or `/output` when that
environment variable is not set. A static copy of the line is in
`entry.txt` in this repository.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/toaster-out python3 main.py
cat /tmp/toaster-out/entry.txt
```
