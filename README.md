# make-fun-news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/inovoyd/make-fun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/inovoyd/make-fun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A deterministic Python renderer (PIL, no network) that draws one 1024×1024 image summing up 3 December 2026's world news: the Kyiv mall missile strike, Houthi missile debris over Riyadh, Nepal's flood death toll, and Nvidia's Senate testimony as bitcoin hit a two-year low. Each headline verified against at least two public sources.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>

## What this is

A deterministic Python renderer (`main.py`, PIL) that draws one 1024×1024
image summarising four verified world-news stories from 3 December 2026.
No AI image generation was used; the layout, text and checks are all in code,
so the image is reproducible byte-for-byte.

## Files

- `main.py` — the renderer (run it: `python3 main.py`, outputs `news-2026-12-03.png`)
- `news-2026-12-03.png` — the rendered image (see note below)
- `sources.md` — the four stories, each verified from at least two public sources
- `build-log.md` — full build transcript (the AI conversation log for this task)
- `hashes.txt` — SHA-256 / MD5 of the image and the two independent renders

Note: the PNG is the deliverable image itself and is attached to the bounty
submission on make.fun; the repository carries the code, sources and logs.

## The four stories (3 December 2026)

1. Kyiv shopping mall struck by a Russian missile — 4 killed, 26 wounded.
2. Houthi missile debris over Riyadh injures 4.
3. Nepal declares 3,915 August-flood missing persons dead.
4. Nvidia CEO Jensen Huang testifies to the US Senate; Bitcoin falls to a
   two-year low around $52,000.

## License

MIT — see `LICENSE`.
