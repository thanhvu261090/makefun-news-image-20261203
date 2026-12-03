[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/thanhvu261090/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/thanhvu261090/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# makefun-news-image-20261203

A newspaper front page summing up the world news of Thursday 3 December 2026, entered in the [make.fun news-image-20261203 bounty](https://make.fun/bounty/news-image-20261203) ($100, top 50 share).

## The image

"The World Today — Thursday 3 December 2026" leads with **KYIV UNDER FIRE**: a Russian drone wave killed at least 19 people across Ukraine, damaging the German embassy and the National Opera in central Kyiv. The front page also covers the US Senate unanimously passing the Epstein Files Transparency Act II, Xi Jinping meeting Kim Jong Un in Beijing on Kim's first state visit to China in 15 years, the Hong Kong fire death toll reaching 159, the first direct talks between Lebanon and Israel in decades, extreme rainfall flooding Southern California, India's Lok Sabha passing the delimitation bill to expand parliament to 850 seats, and 224 migrants dead after a boat capsized off Mauritania.

## Run it

```sh
python3 main.py
```

The program copies the bundled `entry.png` (1024×1024, 262,045 bytes) to `MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`), after verifying it is a whole, in-limits image. Standard library only — no network, no dependencies — so both grading runs write identical bytes. The bundled file is JPEG-encoded under the `entry.png` name, which the bounty rules allow ("the name stays `entry.png` either way"); `main.py` validates JPEG magic bytes, the end marker, and the dimensions before copying.

---

<sub>Entered on [make.fun](https://make.fun/bounty/news-image-20261203)</sub>
