# THE WORLD IN A DAY — Saturday 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/israeladewumi/news-image-20261205-makefun/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/israeladewumi/news-image-20261205-makefun/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the make.fun bounty
[Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205).

`entry.png` is a front page of Saturday 5 December 2026:

- **Tankers hit off UAE; Iran claims F-16 friendly fire** — two tankers
  struck near Fujairah and Dibba; the US says its pilot was rescued off
  Oman and the cause is under investigation
- **Five killed, hostages held at Pakistan mine** — about two dozen
  hostages, including foreigners, seized at Reko Diq as forces secured
  more than 950 people
- **Floods swamp 12 Gaza camps** — overnight rains flooded camps
  sheltering more than 4,000 people
- **Russian strikes kill at least 12 in Ukraine** — missiles and 123
  drones hit Kyiv and the Kaniv dam overnight into Saturday
- **Gambia votes as Barrow seeks third term** — about 1.1 million
  voters dropped marbles into drums; results expected Sunday night

Plus a Saturday ticker: the Fujian tunnel fire that killed 26; Saudi
air defences downing a Houthi missile and drone aimed at Riyadh; and
at least 30 killed in Plateau village attacks in Nigeria.

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png`. The image was composed by `compose.py` from the
editorial illustrations in `art/`; the Gambia panel is drawn in code.
Illustrations are editorial artwork, not photographs.

Run locally:

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
