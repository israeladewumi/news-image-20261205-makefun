# THE WORLD IN A DAY — Saturday 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/israeladewumi/news-image-20261205-makefun/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/israeladewumi/news-image-20261205-makefun/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the make.fun bounty
[Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205).

`entry.png` is a front page of Saturday 5 December 2026:

- **Tankers hit off UAE; Iran claims F-16 friendly fire** — one tanker
  hit early Saturday off Fujairah, a Friday strike off Dibba also
  reported; the US says its pilot was rescued off Oman and the cause
  is under investigation
- **Five killed, hostages held at Pakistan mine** — about two dozen
  hostages, including foreigners, held at Reko Diq as forces secured
  more than 950 people
- **Floods swamp 12 Gaza camps** — overnight rains flooded camps
  sheltering more than 4,000 people
- **Russian strikes kill at least 12 in Ukraine** — missiles and 123
  drones launched overnight into Saturday; ballistic missiles hit
  Kyiv and the Kaniv dam
- **Gambia votes as Barrow seeks third term** — some 1.1 million
  registered voters chose by dropping marbles into drums; results
  expected Sunday night

Plus a ticker of news reported Saturday: the late-Friday Fujian tunnel
fire that killed 26; Saudi air defences downing a Houthi missile and
drone aimed at Riyadh; and Thu–Fri Plateau attacks killing at least
50, groups said Saturday.

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png`. The image was composed by `compose.py` from the
editorial illustrations in `art/`; the Gambia panel is drawn in code.
Illustrations are editorial artwork, not photographs.

Run locally:

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
