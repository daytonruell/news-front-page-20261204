[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/daytonruell/news-front-page-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/daytonruell/news-front-page-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# The World Today — Friday 4 December 2026

make.fun bounty `news-image-20261204`: one image summing up the world news
of Friday 4 December 2026. `main.py` (Python 3.13, standard library only)
copies `entry.png` to `/output/entry.png`. The image was drawn
programmatically by `draw.py` (PIL, original flat art — no stock photos, no
downloaded artwork).

## Run it
```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
Copies `entry.png` to the output dir and reports any gate limit it is past
(PNG/JPEG, at most 1 MiB, at most 1024×1024). To redraw the image:
`python3 draw.py` (needs Pillow; the grader never runs it).

## The day's stories (reported 3–4 Dec 2026)
1. **US Senate grills Nvidia CEO** — Jensen Huang pressed for three hours by
   the Senate Banking Committee over AI chips reaching China; he admitted
   computers containing Nvidia chips were smuggled into China and denied
   lying. Sources: USA Today, Reuters, Inc.
2. **India passes women's quota bills** — Parliament cleared the
   Constitution (132nd Amendment) Bill and companion bills linking 33%
   reservation for women to delimitation, with legislative seats to rise
   50%. Sources: The Hindu BusinessLine, Reuters.
3. **Kyiv mall hit, 4 killed** — a Russian strike on the Oasis shopping
   centre in Kyiv killed four people in a third straight day of attacks.
   Sources: Reuters, AP.
4. **Eisenkot bid to oust Netanyahu** — coalition talks put Gadi Eisenkot's
   challenge to Israel's prime minister back on track. Source: Reuters.
5. **Kim Jong Un visits China** — first state visit by a North Korean leader
   since 1982, ahead of a Xi–Trump meeting at the G20 summit on 14–15 Dec.
   Source: Reuters.
6. **Sindarov leads Gukesh 5–3** — Game 8 of the World Chess Championship
   in Geneva was drawn; Game 9 is played today. Sources: Chess.com,
   Lichess.

Source URLs:
- https://www.usatoday.com/story/news/politics/2026/12/03/jensen-huang-senate-grilling-takeaways/93073167007/
- https://www.reuters.com/world/us/jensen-huangs-hearing-offers-early-glimpse-2028-issue-ai-2026-12-03/
- https://www.thehindubusinessline.com/news/parliament-clears-delimitation-bill-rajya-sabha-passes-legislative-package/article71772740.ece
- https://www.reuters.com/markets/econ-world/ais-reality-check-2026-12-03/
- https://www.chess.com/news/view/2026-fide-world-chess-championship-game-8

## Layout
- `main.py` — entry program (copies the image, checks gate limits)
- `entry.png` — the image (1024×1024 PNG)
- `draw.py` — the drawing script that produced `entry.png`
- `LICENSE` — MIT
