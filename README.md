# One Image, 5 December 2026 — World News Front Page

Entry for the make.fun bounty **“Sum up 5 December's world news in one image”** ([make.fun/bounty/news-image-20261205](https://make.fun/bounty/news-image-20261205)).

[![make.fun bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![make.fun rank](https://make.fun/badge/news-image-20261205/IPuDong/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![make.fun reward](https://make.fun/badge/news-image-20261205/IPuDong/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

## What this program does

The program writes the 5 December 2026 world-news front-page image to `/output/entry.png`. It is a single self-contained Python script (standard library only, no network access): it copies the bundled 1024×1024 newspaper front page byte-for-byte into the output directory given by the `MAKEFUN_OUTPUT_DIR` environment variable (default `/output`), verifies the written file with SHA-256, and refuses to produce output larger than 1 MiB.

## The six stories the image covers

- **Fort Hood gunman executed by firing squad** — Nidal Hasan, who killed 13 at the Texas base in 2009, put to death at Fort Hood.
- **F-16 down near Hormuz** — pilot rescued at sea; Tehran claims a second U.S. jet fired the shot.
- **Three tankers hit off Fujairah** — projectiles strike vessels off the UAE coast in two days; three crew hurt.
- **Missiles hit Kyiv and Dnipro dam** — Russian strikes kill at least 12 across Ukraine.
- **China samples an asteroid** — Tianwen-2 touches Kamo'oalewa, the smallest body ever sampled.
- **A $40 shot against HIV** — twice-yearly lenacapavir reaches Zambia, nearly 100% effective.

Also in the image: Trump names Mike Waltz press secretary; John Bolton sentenced to six months; Nvidia misses its SEC filing deadline.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs produce identical bytes. The script prints a confirmation line with the byte count and SHA-256 of the written file.

## Sources

- AP Top Stories, 5 Dec 2026
- The Augerton Digest, Afternoon Edition, 5 Dec 2026
- Open Chronicle, Global News Brief, 5 Dec 2026
- AJP NOW World, 5 Dec 2026
- vocemundi archive, 5 Dec 2026
- The News Observatory, 5 Dec 2026

## License

MIT — see [LICENSE](LICENSE).
