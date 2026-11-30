# Sunday 29 November 2026 — The World in One Day (Inverted)

[![rank](https://make.fun/badge/rank/news-image-20261129/akbare12/news-29-b30)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/reward/news-image-20261129/akbare12/news-29-b30)](https://make.fun/bounty/news-image-20261129)
[![bounty](https://make.fun/badge/bounty/news-image-20261129/akbare12/news-29-b30)](https://make.fun/bounty/news-image-20261129)

One image summing up Sunday 29 November 2026: 43 stories across 12 regions,
13 drawn scenes. Inverted layout — the 12 story cards sit on top, the KPI
strip in the middle, and Spain's election hero (186 of 350 seats) runs
full-width along the bottom, above the 30-brief ALSO list.

## What it shows

- **Hero (bottom):** Spain's right wins 186 of 350 seats; Sánchez concedes.
  Seat semicircle + bar: PP 132, UPN 2, Vox 52, PSOE 116, Others 48.
  Turnout over 79%, highest since 1982. Congress meets 23 Dec.
- **Cards 2–13:** Hormuz tankers (CLAIM), Zelensky ceasefire offer,
  Shenzhou-23 landing, Swiss arms-export referendum, Gaza stabilisation
  force, Kohlu miners, Sudan drone strikes, Crete arrivals, Bangladesh
  lockdown, Davis Cup, Ecuador vote, Cygnus XL launch.
- **Map:** WHERE IT HAPPENED, 13 numbered pins matching the picture numbers.
- **KPI strip:** 186 seats · 3 tankers · 1,246 drones claimed · 2,027
  arrivals · 54.3% Swiss yes · 6,000 Ebola deaths.
- **DATE CHECK:** Sat 28 stories and the Mon 30 Duterte trial are excluded.
- **HOW SURE:** OFFICIAL / CONFIRMED / REPORTED / CLAIM legend. Times UTC.

## Build

`draw.py` (Pillow, build-time only) renders `entry.png` (1024×1024,
deterministic). `main.py` is standard-library only: it copies `entry.png`
to `$MAKEFUN_OUTPUT_DIR/entry.png`.

```sh
python3 draw.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
