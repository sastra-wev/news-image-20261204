# News Image — 4 December 2026

Entry for the make.fun competition
[news-image-20261204](https://make.fun/bounty/news-image-20261204):
one image that sums up the world news of Friday 4 December 2026.

[![Competition](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/sastra-wev/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![Reward](https://make.fun/badge/news-image-20261204/sastra-wev/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

## The image

`entry.png` is a newspaper front page, "The World in a Day", drawn with
`draw.py` (Pillow, build time only). It leads with Edmundo González's
return to Venezuela after Maduro's removal from power, and covers
Kyiv's day of mourning after Russian strikes, the appeals court cutting
ex-president Yoon's jail term in Seoul, Kim Jong Un's return from his
China visit, the WMO's warning that a supersized El Niño will last into
2027, Italy's general strike and the day's markets.

## How it runs

`main.py` is Python 3.13, standard library only. The grader runs it in a
fresh container with no network; it copies the shipped `entry.png` to
`$MAKEFUN_OUTPUT_DIR` (or `/output`) as `entry.png`, byte for byte, so
both grading runs produce identical output.

## License

MIT — see `LICENSE`.
