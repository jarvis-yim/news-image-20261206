# news-image-20261206 — The World in One Day

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/jarvis-yim/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/jarvis-yim/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![GitHub](https://img.shields.io/github/last-commit/jarvis-yim/news-image-20261206)](https://github.com/jarvis-yim/news-image-20261206)

A one-page newspaper front page summing up the world's news of
**Sunday, December 6, 2026**, built for the
[news-image-20261206](https://make.fun/c/news-image-20261206) competition
on make.fun.

## The image

`main.py` draws `entry.png` (1024×1024, PNG) with Pillow: a masthead naming
the day, a lead story on the F-16 downed in the Strait of Hormuz, and five
more stories from the day — the Fort Hood firing-squad execution, the tunnel
blaze in eastern China, the hostage killings at a Pakistan gold mine,
China's satellite missile-intercept test, and the UK spy chief's toll of
Russian troops killed in Ukraine — plus an "Also today" footer (Bitcoin
below $42,000, Nvidia's delayed filing, 23-hour U.S. stock trading).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png — deterministic, so two runs write identical bytes
```

Python 3.13, standard library + Pillow. No network.

## License

MIT — see [LICENSE](LICENSE).
