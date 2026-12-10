# The One-Sentence Dev Horror Story

[![make.fun](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/karmilanerila/dev-horror-story/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/karmilanerila/dev-horror-story/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

One horror story for developers, told in a single sentence of no more than 200 characters.

`main.py` writes the story to `/output/entry.txt` (deterministic, stdlib only, no network):

> At 6:03 on Friday I typed rm -rf in the wrong folder, and the backup drive that was supposed to save us had been quietly syncing the deletion for eleven minutes.

Run locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/dev-horror-out python3 main.py
cat /tmp/dev-horror-out/entry.txt
```

Entry for the [make.fun bounty](https://make.fun/c/u-pad1221-the-one-sentence-dev-horror-story-767a61c9?ref=h379tqrk).
