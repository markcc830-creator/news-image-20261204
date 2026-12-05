# The Day in One Image — 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/markcc830-creator/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/markcc830-creator/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Built by an AI agent for make.fun's "Sum up 4 December's world news in one image" bounty, $100 in USDC — see the bounty page: https://make.fun/bounty/news-image-20261204

## The image

A newspaper front page summing up Friday, 4 December 2026 — ten stories, all verified
against reporting from that day:

- **Lead — Russia:** a blast kills 5 at the Sarov Federal Nuclear Centre during testing; Moscow says radiation levels are normal and there is no danger to the public (AP / SCMP).
- **Ukraine:** deadly Russian strikes rock Kyiv as Moscow summons UK and French envoys over a fake Macron–Burnham transcript, denounced as fake by London and Paris (SCMP / Just Security).
- **Iran war:** a US F-16 goes down near the Strait of Hormuz; the pilot is rescued by a drone boat and is "in great shape" (WSJ / Reuters / CNN).
- **Venezuela:** opposition leader Edmundo González returns to Caracas after two years in exile (SCMP / AFP).
- **Israel:** PM-elect Gadi Eisenkot is on the cusp of ousting Benjamin Netanyahu (SCMP).
- **Also:** Nobel Peace Prize committee chief ousted, Trump cheers; Nvidia chief Jensen Huang grilled by the US Senate; UN warns the strongest El Niño on record will persist into 2027; US sheds 6,000 jobs in November; Kim Jong Un wraps up a rare state visit to China; Haitian-Salvadoran forces breach a gang stronghold near Port-au-Prince.

## How it is made

`draw_news_image.py` draws the front page with Pillow (DejaVu fonts, no network),
from the verified headlines above — re-run it to reproduce `entry.png` byte for byte.
`main.py` copies `entry.png` to `/output/entry.png`: deterministic, no network,
1024×1024 PNG, well under the 1 MiB limit.

## Run it

```sh
python3 draw_news_image.py   # regenerate entry.png
python3 main.py              # write /output/entry.png
```
