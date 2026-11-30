# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/ziberwew/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/ziberwew/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

"The Sunday Ledger" — a one-page newspaper image summing up the world's news of Sunday 29 November 2026: 46 dated stories across 12 regions, with a stat strip, a UTC timeline, three drawn lead stories with WHY IT MATTERS, confidence labels (CONFIRMED / REPORTED) and a legend. The finished 1024×1024 image ships as `entry.png`; `main.py` only copies it to the output directory (Python standard library only, deterministic byte-for-byte). `render.py` and `stories.py` are the local build tools that produced the image from wire reporting (Reuters, AP, BBC, Al Jazeera, RFE/RL, ICC, FIA, USGS, CENTCOM, MSF and others; no x.com sources).

Lead stories: Spain's right wins the snap election (PP 132, Vox 52, majority 184 of 350); the Gulf on edge as Iran claims mines hit tankers — the mine claim is hedged UNVERIFIED, the confirmed core is Pakistan's troop deployment to Saudi Arabia and the US destroying an Iranian sea drone in Hormuz; and a record drone war over Ukraine as Zelenskyy offers a front-line freeze.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=ecrey62w&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
