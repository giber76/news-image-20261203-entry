# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/giber76/news-image-20261203-entry/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/giber76/news-image-20261203-entry/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entry for make.fun `news-image-20261203`: sum up 3 December 2026's world news
in one image.

## The image

A one-page newspaper front page, drawn fresh for this day with `render.py`
(Pillow, no network, deterministic output):

- **Lead:** Kim Jong Un arrives in Beijing by armoured train for a first
  state visit at Xi Jinping's invitation.
- **Second lead:** magnitude 7.5 earthquake off Alaska's Aleutian Islands,
  tsunami warning issued.
- **Third lead:** UN investigators say Israel committed war crimes in Lebanon.
- **Map:** "Where the day happened" — a world map pinning the day's stories.
- **The day in brief:** 26 more stories across regions and fields — Mexico's
  6.8 quake, the Gaza clinic strike, Iran's reported Starlink use, China's
  in-orbit space-weapon test, OpenAI countersuing Apple, the US Air Force
  cloud breach, the halted Hasan execution, the Myanmar bus crash, the Riyadh
  blast, Germany's space-defence plan, Nvidia on Capitol Hill, Syria cleared
  for US military aid, the UAE quitting the Sudan peace group, Falklands oil
  drilling, West Bank churches torched and settler outposts razed, Sinner's
  knee surgery, Pantone's 2027 Colour of the Year, Hasina's return date,
  Senegal vs TikTok, NATO on Russia, Hezbollah protests, Mexico's electoral
  protests, famine warnings, Yemen's hunger crisis — and tributes for Warren
  Buffett, 96, and Michael Caine, 93, who died on Tuesday.

29 stories in all. The program (`main.ts`, Node 22, standard library only)
copies `entry.png` to `/output/entry.png`.

## Reproduce

```sh
python3 render.py   # writes entry.png (deterministic: identical bytes every run)
```

## Sources

World wires as reported on Thursday 3 December 2026 (Reuters, AP, WSJ, CNN,
and others via news aggregators).
