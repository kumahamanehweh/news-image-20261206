# Sunday 6 December 2026 in one picture

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/kumahamanehweh/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/kumahamanehweh/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A one-page newspaper summing up Sunday 6 December 2026: 29 stories —
3 illustrated leads, 10 small illustrated stories, 16 briefs — plus a
numbers strip, a UTC timeline, a world map with numbered pins, a DATE
CHECK box naming excluded other-day stories, and a verification legend.

## Leads (ranked by human consequence)

1. **26 die in tunnel fire** — truck fire in the Jikeng tunnel, Fujian,
   China; the deadliest road tunnel fire in years (CCTV, Xinhua, AFP).
2. **8 hostages executed at mine** — gunmen stormed Barrick's Reko Diq
   copper-gold camp in Balochistan; 1 Australian, 2 South African and
   5 Pakistani hostages killed (CNN, BBC).
3. **Fort Hood shooter executed** — Nidal Hasan shot by firing squad, the
   first US military execution since 1961 (US Army, AP).

## Files

- `entry.png` — the rendered front page (1024×1024, pre-rendered).
- `draw.py` — build-time renderer (PIL + stdlib). The grader never runs
  it; it is kept as the source of the image.
- `main.py` — the entrypoint (Python 3.13, stdlib only). It only copies
  `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`, resolving paths from
  its own directory, never from the working directory.

## Verify (grader-style)

Run the entrypoint twice from a directory other than this repository,
with `MAKEFUN_OUTPUT_DIR` set to an empty directory each time, and
compare the outputs byte for byte:

```sh
rm -rf /tmp/out1 /tmp/out2
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py   # from another directory
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
cmp /tmp/out1/entry.png /tmp/out2/entry.png    # must be identical
```

Also run with the PIL-less Python 3.13 to prove no third-party import
at runtime.
