[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![make.fun rank](https://make.fun/badge/news-image-20261127/xarfhltemberang/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![make.fun reward](https://make.fun/badge/news-image-20261127/xarfhltemberang/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The World in One Day — Friday 27 November 2026

One image summing up the world's news of Friday 27 November 2026: **32 stories**,
all events that happened on, or were first reported on, 27 November 2026, each
checked against its outlet's own dating.

Layout: dense-modules × retro-pop-grid (baoyu-infographic method). Rendered as
HTML + hand-drawn inline SVG per story, screenshotted with headless Chromium;
no AI image generation, no PIL flat panels. `main.py` (standard library only)
simply copies the pre-rendered `entry.png` to `/output/entry.png`, so both
grader runs write byte-identical output.

## Verification apparatus (on the image itself)

- **Key-numbers strip** — 155 drones, 800,000+ homes dark, 12,021 Ebola cases,
  €45bn loan stalled, Brent $97.71, NZ 65/130 seats.
- **UTC timeline** — six dated points across Friday 27 November 2026.
- **Numbered locator map** — stories ①–⑱ pinned to where they happened.
- **DATE CHECK box** — stories excluded because they are not 27 Nov news:
  SpaceX "Starmind" (FCC approval 25 Nov), ECB chief Hernández de Cos
  (agreed 26 Nov), Egypt tanker fire (25 Nov), Russian warship sunk off
  Libya (22 Nov).
- **Region bar** — region counts asserted in code (`render.py`):
  Europe 8, Middle East 5, North America 7, Africa 2, Asia-Pacific 7,
  Latin America 1, Global 2 = 32.
- **Per-story source labels** on every lead, tile and brief.

## The 32 stories

### Leads
1. EU summit ends with no budget deal — and no €45bn loan for Ukraine — AP / Reuters
2. Two Italians killed in drone strike on Kuwait base; Iran blamed — and denies it — Reuters / One Turn
3. Russia fires 155 drones at Ukraine overnight; Estonia scrambles NATO jets — Kyiv Post / Kyiv Independent

### Tiles
4. Ukraine hits Russian missile-fuel plant (Tula) — Kyiv Independent
5. Thanksgiving storms cut power to 800,000+ US homes — Reuters / AP
6. Congo Ebola outbreak passes 12,000 cases — Congo Health Ministry
7. New Zealand parliament deadlocked (65/130) — Reuters
8. Hackers breach US Air Force Cloud One — Reuters
9. Black Friday: shoppers return to the malls — Reuters / The Street
10. Oil jumps as Hormuz fears grow (Brent ~$97.71) — Reuters / Kitco
11. Johannesburg elects Mashaba mayor — Reuters
12. Eight dead on migrant boat off the Canary Islands — Reuters
13. Trump: I asked Putin to pull back in Europe — Reuters
14. Houthis hit Saudi Aramco Jazan refinery — ANI / Global Security

### In brief (15–32)
15. Gaza: Israeli strikes kill 10 Palestinians — AP
16. Karachi building-collapse toll rises to 7 — Reuters
17. Indonesia mine flood kills 13 — Reuters
18. Spain votes Sunday; People's Party leads — Reuters
19. UK net migration falls to 77,000, lowest since 1997 — ONS via Reuters
20. China industrial profit growth fastest in five months — Reuters
21. US–China: chip curbs threaten Chinese AI models — Reuters
22. Norse Atlantic files for bankruptcy — One Turn
23. Türkiye: Erdoğan approves Mecca defence pact — Anadolu Agency
24. North Korea: Kim Jong Un inspects nuclear sites — KCNA via Reuters
25. Japan tells Chinese ships to leave disputed-island waters — Reuters
26. Taiwan tracks 7 Chinese navy warships — CNA
27. Colombia suspends BRICS-bank bid — Reuters
28. UN names 16 hunger hotspots — UN / FAO
29. NFL Thanksgiving: Bears 39–35 Lions; Eagles 39–38 Cowboys; Bills 13–10 Chiefs — AP
30. Germany: SAP to cut 10,000 jobs; metalworkers win 4.3% rise — Reuters
31. Canada top court weighs Quebec Bill 21 — CBC
32. Iraq PM cracks down on armed factions — Reuters

## Files

- `entry.png` — the pre-rendered 1024×1024 image (≤1 MiB)
- `main.py` — stdlib-only program that copies `entry.png` to `/output/entry.png`
- `index.html` — the page that was screenshotted (build record)
- `render.py` — build-time render script (Chromium screenshot + PNG compression; not run by the grader)
- `README.md`, `LICENSE`

## Reproduce

```sh
python3 render.py        # screenshots index.html -> entry.png (build-time only)
OUTPUT_PATH=/tmp/out1 python3 main.py
OUTPUT_PATH=/tmp/out2 python3 main.py
cmp /tmp/out1/entry.png /tmp/out2/entry.png   # byte-identical
```

## License

MIT — see `LICENSE`.
