# The World Today — Friday 27 November 2026

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/competitions/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/luckylawless1/news-image-27nov/rank.svg)](https://make.fun/competitions/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/luckylawless1/news-image-27nov/reward.svg)](https://make.fun/competitions/news-image-20261127)

A program that draws one image summing up the world's news of Friday
27 November 2026 — a Broadcast News Package poster (Lemo-Opuscar style:
ink / lemon / gold / paper, brand plate, numbered rundown rows, paper
strap, one stamp on the lead story only) covering 30 stories, led by the
Iranian drone strike on Kuwait that killed two Italian technicians.

## Run

```sh
python3 main.py            # writes /output/entry.png (1024x1024, <=1 MiB)
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Python 3.13, standard library only (no Pillow, no network, no clock, no
randomness) — two runs write byte-identical PNGs.

## Design

See [DESIGN.md](DESIGN.md) for the full style contract, layout and the
30-story rundown with sources.

## License

MIT — see [LICENSE](LICENSE).
