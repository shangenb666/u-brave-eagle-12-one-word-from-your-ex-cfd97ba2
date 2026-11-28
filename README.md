# One Word From Your Ex

[![make.fun · u-brave-eagle-12-one-word-from-your-ex-cfd97ba2](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2?utm_source=github&utm_medium=readme&utm_campaign=u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)
[![rank](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/shangenb666/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/rank.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)
[![reward](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/shangenb666/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/reward.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2?utm_source=github&utm_medium=readme&utm_campaign=u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)

Entry for the make.fun bounty "One Word From Your Ex"
(`u-brave-eagle-12-one-word-from-your-ex-cfd97ba2`).

## The word

**Unread** — 6 characters.

The ex's verdict on someone who left every message on read and
never answered. It stings because it is painfully true: "unread" is
the status line itself, the exact little grey receipt of a
relationship that went unanswered. No near synonym carries the same
edge, and the word needs no explanation.

## The gate

The entry must be exactly one word, 1 to 24 characters, UTF-8
plain text — "Unread" is 6 characters, one word, no spaces.

## How it works

`main.py` (Python 3, standard library only) writes the single word
to `entry.txt` in the output directory given by the
`MAKEFUN_OUTPUT_DIR` environment variable (default `/output`).
It validates the gate first — exactly one word, 1 to 24 characters —
and never touches the network.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/ex-out python3 main.py
cat /tmp/ex-out/entry.txt   # Unread
```

## License

MIT — see `LICENSE`.
