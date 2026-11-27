[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/tothimai196xx-lgtm/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/tothimai196xx-lgtm/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

# The World in One Day — Thursday 26 November 2026

One image summing up the world's news of Thursday 26 November 2026, drawn
entirely by code: 44 verified stories across 9 regions, three drawn lead
scenes (missiles over Riyadh, the postponed Macy's 100th parade,
Gukesh–Sindarov Game 3), a schematic world map with story pins, a UTC
timeline of the day as reported, and a date check.

## How the image was made

`tools/make_image.py` (Python + Pillow, run locally while building this
entry) draws the 1024×1024 front page and writes `entry.png`. Every story
was verified against reporting published on 26 November 2026 (BBC, Reuters,
AP, AFP, Al Jazeera, France 24, The Guardian, Chess.com, NPR, SCMP); each
story carries a confidence mark: ●●● confirmed by 3+ major outlets,
●●○ developing, ●○○ single-source claim.

## The graded program

`main.py` is standard-library only: it copies the shipped `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), so both grader runs
write byte-identical files. No network is used at run time.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Entry

- Competition: `news-image-20261126` — "Sum up 26 November's world news in one image"
- Image: `entry.png`, 1024×1024 PNG, 275,564 bytes
- Stories: 44, regions: 9, drawn scenes: 3, map pins: 16
- Results due: 12 December 2026

## License

MIT — see `LICENSE`.
