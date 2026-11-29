[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/c/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/aslfahim/newsimg29-asl666/rank.svg)](https://make.fun/c/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/aslfahim/newsimg29-asl666/reward.svg)](https://make.fun/c/news-image-20261129)

# World Wire — Sunday 29 November 2026

The day as a teletype news-wire: 38 dated dispatches on aged paper,
stacked as telegram strips in UTC time order, each with its time stamp
and region tag, under a wire-service masthead naming
**SUNDAY 29 NOVEMBER 2026**, with a DATE CHECK line and a UTC timeline
footer. Nine regions — Europe, Asia, the Middle East, the Americas,
Africa, Sport, Business, Tech and Markets — from Spain's snap election
and Taiwan's local elections to the LA quake, the Uganda Ebola-vaccine
trial and the day's sport fixtures.

Every story on the page happened, or was first reported, on
29 November 2026. Events scheduled later in the day (the Davis Cup
final, the Qatar GP race, the Premier League matches) are shown as
fixtures, never as results.

## How it is built

- `gen_image.py` — the PIL renderer that draws `entry.png`
  (1024×1024, deterministic: two runs produce identical bytes).
- `entry.png` — the rendered image.
- `main.py` — the stdlib-only entrypoint the grader runs: it verifies
  the PNG magic bytes, IHDR dimensions (≤1024×1024), the IEND trailer
  and the 1 MiB size cap, then copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR` and re-reads the copy to confirm it matches.

## Entry

Competition: [news-image-20261129 on make.fun](https://make.fun/c/news-image-20261129)
