# The World in One Day — Friday 4 December 2026

![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)
![rank](https://make.fun/badge/news-image-20261204/masaji129980-crypto/news-image-20261204-entry/rank.svg)
![reward](https://make.fun/badge/news-image-20261204/masaji129980-crypto/news-image-20261204-entry/reward.svg)

[make.fun bounty](https://make.fun/bounty/news-image-20261204)

## What this is

One newspaper-style image that sums up the world news of **Friday 4 December
2026**. The date is named in the masthead, and each of the day's stories gets
its own panel: a drawn picture, a short headline and a one-line caption, so a
viewer who missed the day can tell what happened from the image alone.

The image was drawn entirely in code (`draw.py`, using Pillow at build time
only) — every pictogram is original flat artwork, no copied photographs.

## The stories

1. **Kyiv, Ukraine** — Russia strikes Kyiv for a third straight day; a
   shopping mall is hit and five people are killed as attacks on cities go on.
2. **Beijing, China** — Kim Jong Un ends his state visit to China after
   meeting Xi Jinping.
3. **New Delhi, India** — Parliament passes the women's reservation and
   delimitation bills.
4. **Sudan** — The UAE withdraws from the Quad working on the Sudan conflict.
5. **Horn of Africa** — The UN seeks $2.8bn to tackle hunger as famine risk
   grows.
6. **Washington, USA** — Nvidia chief Jensen Huang is grilled in public at
   the US Senate.
7. **Also today** — World Chess Championship: Gukesh draws Game 7 with
   Sindarov in Geneva; the UN says the strongest El Niño on record is set to
   peak in December–January.

## How it runs

`main.py` is standard library only: it copies the committed `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png` in the grader) and
prints a warning on stderr if the picture is past the gate's size limits.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `entry.png` — the image (1024×1024 PNG)
- `draw.py` — the build-time script that draws it (Pillow; not run by the entry)
- `main.py` — the entrypoint (stdlib only)
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.
