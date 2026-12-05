# THE WORLD IN ONE DAY — Friday 4 December 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/faishalhamdani11/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/faishalhamdani11/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

One image that sums up Friday 4 December 2026's world news — entry for the
make.fun bounty ["Sum up 4 December's world news in one image"](https://make.fun/bounty/news-image-20261204).

The day is drawn as an **illustrated newspaper front page**: 26 stories across
6 regions, every one of them dated Friday 4 December 2026.

- **Three lead panels with drawn scenes** — a blast at Russia's Sarov nuclear
  centre killing five staff (radiation normal); Iran's IRGC Navy saying three
  tankers hit mines in the Strait of Hormuz; Trump defending Nvidia chief
  Jensen Huang after Senate grilling over China chip smuggling.
- **Eight secondary cards** — UK–France reject Moscow's "fake" Macron–Burnham
  transcript; a Houthi strike kills Syria's navy chief in Saudi Arabia; the EU
  reportedly releases €1.79bn in defence funding for Ukraine; Indonesia's Papua
  unrest toll rises to 62; Edmundo González returns from exile; the Philippine
  vice president testifies in her impeachment trial; Hezbollah blocks Beirut
  roads; Kim Jong Un wraps a rare China visit.
- **Fifteen one-line briefs** — Bolton sentenced, U.S. jobs down, Nobel chair
  ousted, "human zoo" remains repatriated, Russian bases near Finland/Norway,
  Poland's air-defence warning, Rubio on peace talks, TikTok in Senegal,
  Salvadoran troops in Haiti, Canada's climate plan, IMO deadlock, the 260th
  House seat, $471M super-PAC spending, Gates on cyberattacks, Italy's strike.
- A **stats strip** (62 · 5 · €1.79bn · $471M) and a **DATE CHECK** box:
  3 Dec and 5 Dec items were deliberately left out.

Every claim is attributed to its source on the page. Sources: Reuters, AP,
BBC, WSJ, NYT, Axios, Just Security and Open Chronicle, cross-checked on
5 December 2026.

## Running it

```
node main.ts   # writes /output/entry.png
```

`main.ts` copies the shipped `entry.png` (1024×1024, 138,421 bytes) to the
output directory (`MAKEFUN_OUTPUT_DIR`, else `/output`, else `./output`),
byte for byte, so repeated runs are identical.

## How the image was made

`frontpage.py` draws the whole page with Python + Pillow (Liberation fonts)
from structured story data: masthead with the date and a red kicker naming
the top three stories, region pills, a numbers strip, three lead panels with
code-drawn scenes (the Sarov labs, three mined tankers, the White House
columns with an AI chip), eight place cards, the briefs columns and the
date-check box. The render is deterministic — the same story data always
produces the same PNG (sha256
`5539cbb2510514ff72def18b1f634c0256596592cfd246e1b5f48ff42e6c2254`).

No network, no downloaded images, no photos: every letter and shape is drawn
by the program itself.

## Licence

MIT — see `LICENSE`.
