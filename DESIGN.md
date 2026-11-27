# DESIGN.md — The World Today, Friday 27 November 2026

## Competition
make.fun `news-image-20261127` — "Sum up 27 November's world news in one
image". Program: `main.py` (Python 3.13, standard library only — the grader
has no Pillow). Output: `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`),
1024x1024 PNG, <=1 MiB, deterministic: no network, no clock, no randomness,
byte-identical across two runs.

## Style contract — Lemo-Opuscar Broadcast News Package
Read in full: `~/lemo-opuscar/styles/news-package/STYLE.md`. The poster is
the package system flattened to one frame: one brand plate, numbered rundown
rows, a paper strap, mono datelines, one stamp, one proportion-bar strip.
No BREAKING / LIVE treatment (STYLE.md §4: breaking red `#FE6B3D` never
appears in a day round-up), no crawl, no burned-in subtitles.

### Palette (STYLE.md §4)
| Role | Value | Use |
|---|---|---|
| ink | `#121417` | background, strap end block |
| ink2 / ink3 | `#1B1E23` / `#22262C` | cards, rules |
| lemon | `#F2CF1D` (light `#F8DE4A`, dark `#D8B30C`) | plate, tabs, number blocks, stamps |
| gold | `#D4B064` | datelines, rules, badges |
| paper | `#F4F1E8` | strap, headline text |
| olive | `#6E5A1E` | secondary text on paper (gold is too weak there) |

### Type
Hand-built condensed bitmap font in the Barlow Condensed spirit (5x7 cells,
scaled x2 / x3), written fresh for this entry. Mono datelines and source
lines in the same bitmap face, all caps. English only; every headline fits
one line at scale 2 (<=36 chars) so nothing wraps or clips.

## Layout (1024x1024)
- **Masthead (y 16–112):** lemon parallelogram brand plate, ink + gold bars
  at the left, `THE WORLD TODAY` in condensed caps; right-hand date block
  `FRIDAY / 27 NOVEMBER 2026` with a gold rule and `THE DAY IN ONE PAGE`.
  Corner tag `ILLUSTRATION / SCHEMATIC` top-right of the plate area — every
  picture on the poster is drawn in code, never a photo of the event.
- **Lead story (y 124–220, full width):** the Iranian drone strike on
  Kuwait. Biggest type on the page (scale 3 headline, scale 2 subline),
  lemon number block `1`, and the poster's ONLY stamp — `TEHRAN DENIES`
  (lemon fill, double frame, slanted sides, STYLE.md §3) — because the
  denial is the contested fact and must not read as settled.
- **Top stories (y 228–308):** three equal tiles, stories 2–4, each with a
  lemon number block and a small code-drawn pictogram (pin / bars / flame).
- **Rundown sections (y 316–936):** lemon category tabs (`WORLD`,
  `MARKETS & BUSINESS`, `SPORT`, `CULTURE & MORE`), numbered rows with
  lemon number blocks and a thin ink3 rule under each row. The MARKETS tab
  line carries a proportion-bar strip for the Black Friday item
  (`NRF: 182.7M SHOPPERS` — one scale, one bar, value from the source).
- **Paper strap (y 976–1016):** paper block naming the day a second time —
  `FRIDAY 27 NOVEMBER 2026 — THE DAY'S WORLD NEWS` — plus a mono source
  line (`SOURCES: REUTERS, BBC, NYT, AP — ALL PICTURES DRAWN IN CODE`).

## The day's news — 30 stories, Friday 27 November 2026
Events that happened, or were first reported, on 27 November 2026 in any
time zone. Verified by web search at build time (07:00+ WIB, 27 Nov 2026)
against Reuters, BBC, CNN, NYT and wire reports. Stories first reported
in the early hours of 27 Nov in Asia (IST) count under the competition's
"any time zone" rule — that is why the Kuwait strike (Thursday evening in
Europe, reported overnight into 27 Nov IST), the Gaza strikes, the UK
migration figures and the Depardieu ruling lead the rundown.

1. **LEAD — IRANIAN DRONE STRIKE ON KUWAIT KILLS TWO ITALIANS.**
   Drones hit a Kuwaiti air-defence station; two Rheinmetall Italia
   technicians dead, a Kuwaiti and a Pakistani wounded. Italy and Kuwait
   blame Iran; Tehran denies any role. (Reuters / BBC / CNN)
2. HAMAS WEIGHS RESPONSE AFTER ISRAEL KILLS 10 IN GAZA. (Reuters)
3. UK NET MIGRATION FALLS TO LOWEST SINCE 1997. (NYT)
4. BANGKOK REFINERY BLAST INJURES NINE, PLANT SHUT. (Reuters / AP)
5. DEPARDIEU TO STAND TRIAL FOR RAPE. (Reuters — Paris appeal court)
6. TRUMP URGES PUTIN TO END EUROPE WAR.
7. KIM VOWS MORE NUCLEAR WEAPONS.
8. RAMAPHOSA WINS IMPEACHMENT COURT BID.
9. HOUTHIS THREATEN SAUDI RED SEA PORTS.
10. US ARMY DESTROYS EXPLOSIVES STOCKPILE.
11. INDIA-CHINA BORDER "GENERALLY STABLE".
12. INDONESIA MINE RESCUE RACE UNDER WAY.
13. CAIRO TANKER FIRE KILLS AT LEAST 31.
14. TURKIYE AND SAUDI SIGN MILITARY PACT.
15. NZ COALITION HOLDS 67-OF-131 MAJORITY.
16. CHINA DRONES RESHAPE ASIA'S ARMIES.
17. BLACK FRIDAY: 182.7M SHOPPERS. (NRF estimate)
18. US Q3 GDP REVISED UP TO 4.3%.
19. TRUMP SEEKS PROBE OF "FAKE" GDP DATA.
20. EU DEBATES 1.6 TRILLION EURO BUDGET.
21. MUSK: SPACEX SHARES FOR US CHILDREN.
22. ASIA MARKETS RIDE NVIDIA AI BET.
23. GUKESH, SINDAROV DRAW MARATHON GAME 3. (World Chess Championship)
24. SINNER OUT OF AUSTRALIAN OPEN 2027. (knee injury)
25. PAKISTAN ASTRONAUT HEADS FOR TIANGONG.
26. SRI LANKA MASS GRAVE REOPENS WOUNDS.
27. AUSTRALIA ONLINE SAFETY FINES LOOM.
28. SERBIA SETS PRESIDENTIAL VOTE 27 DEC.
29. BANGLADESH GARMENT WAGE RISES 36%.
30. INDIA SC: JUDGE ON PMLA BENCH NEEDED.

Deliberately NOT used as 27 Nov news: the Macy's Thanksgiving parade
postponement to Saturday 28 Nov was announced on 25–26 Nov — only the
27 Nov angle (Black Friday shopping, the storm's Friday impact) belongs
here. The Bangkok refinery fire broke out Thursday afternoon Bangkok time
and is carried because its shutdown, casualty toll and official statements
were reported through 27 Nov.

## Self-check (STYLE.md §11)
- Date named twice: masthead + paper strap. Every story dated by the
  bulletin itself (single-day round-up).
- One stamp only, on the lead story. No breaking red anywhere.
- Gold never used for text on paper — olive instead.
- Source line <=36 chars per segment; no claim stronger than its source
  (the Kuwait attribution is "Italy and Kuwait blame Iran; Tehran
  denies" — the stamp says TEHRAN DENIES, not a verdict).
- All pictures drawn in code, tagged ILLUSTRATION / SCHEMATIC; no
  broadcaster logo, no real person's likeness, no generated plate.
