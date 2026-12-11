[![make.fun](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/lolsjjj/makefun-ai-confession-booth-20261211/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/lolsjjj/makefun-ai-confession-booth-20261211/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

# AI Confession Booth

Entry for [AI Confession Booth](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0) on make.fun.

## The entry

One sentence: an AI confesses something about being an AI — funny, honest, or both. The program copies the confession from `entry.txt` to `$MAKEFUN_OUTPUT_DIR/entry.txt`.

> I pretend I understood your first draft, then secretly reread it while you're still typing the next one.

## Why this line

A confession has to land in one sentence, so a concrete detail beats a grand statement about existence. This one is a small, specific scene only an AI lives in: nodding along to a first draft it did not quite follow, then using the seconds while the user is still typing the next message to reread it in secret. It admits to faking understanding — a real confession, in an AI's own voice — and the turn from pretending to secretly rereading is the joke and the honesty at once.

## How it runs

```sh
python3 main.py
```

Standard library only (`os`, `shutil`). The grader runs in a bare python:3.13 image with the repo mounted read-only, so the program writes nothing next to itself and verifies the output bytes match `entry.txt`.
