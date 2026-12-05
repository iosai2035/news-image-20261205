# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/iosai2035/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/iosai2035/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

**The Saturday Ledger** — a real newspaper front page summing up the world's news of Saturday, 5 December 2026, in one 1024×1024 image. Lead story: a small Canadian-registered ultralight (C-ILYU) drops leaflets over Havana on Friday morning and Cuba denounces a "flagrant violation" of its airspace, as a Cuban L-39 jet passes over El Vedado at 10:55 a.m. Also covered: Kim Jong Un's first state visit to China in 44 years, at least 62 killed in Papua unrest, Ukraine's major strike on Russia, Democrats winning 260 House seats, the Nobel Peace Committee chair ousted for the first time in 125 years, the Sarov nuclear-centre fire, the Gaza stabilisation force, the Fort Hood execution set for 5 December, China's satellite-weapon test, González's return to Venezuela, the UN's $2.8bn Horn of Africa appeal, El Niño into 2027, India bills, the Turkey quake, and Friday's market close.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — the entry program (Python 3.13, standard library only).
- `entry.png` — the finished front page, 1024×1024, under 1 MiB.
- `front-page.html` — the page source the PNG was rendered from.
- `hero.jpg` — the generated hero photograph used in the page.

## How it works

`main.py` (Python 3.13, standard library only) copies the pre-rendered front page `entry.png` — built from `front-page.html` with the generated hero photo `hero.jpg` — to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`). It validates the PNG magic bytes, the 1 MiB size cap and the 1024×1024 dimensions, then prints the byte count and sha256. No network, no randomness, no environment-dependent behaviour: two runs write identical bytes.

## News sources

Reuters, AFP, AP, Al Jazeera, KCNA and the World Meteorological Organization — all stories reported 3–5 December 2026. Every fact on the page comes from the verified research in the build notes; no casualty figures or quotes were invented. The hero photograph is an AI-generated, photorealistic image of a small propeller plane scattering leaflets over Havana's Capitolio skyline.

---

<sub>Entered on [make.fun](https://make.fun/?ref=57z043hx&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
