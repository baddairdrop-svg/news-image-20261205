# THE WORLD IN ONE DAY — Saturday 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/baddairdrop-svg/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/baddairdrop-svg/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

A 1024×1024 premium editorial front page summing up the
world news of Saturday 5 December 2026, drawn entirely by
`main.py` with the Python standard library only.

27 stories are shown (10 main cards in a 3+3+4 layout,
17 additional stories),
selected from a locked research database of 58 verified
stories across 13 regions (190 candidates checked, 69 held
in DATE CHECK). Every story happened or was first reported
on 5 December 2026 UTC and carries its source and
verification status. Wrong-date items are disclosed in the
DATE CHECK strip, never counted. Cumulative tolls keep
cumulative wording.

Type is set from baked DejaVu glyph bitmaps (`glyphs.py`,
generated once by `gen_glyphs.py`). All illustrations are
original procedural drawings in `scenes.py` — no photographs,
no stock art, no AI-generated imagery, no AI-generated text.

Run: `python3 main.py` writes `/output/entry.png`
(or `$MAKEFUN_OUTPUT`). Output is deterministic and
byte-identical across runs. The program also runs under the
grader flags `python3 -P -s` from any working directory.

## About

Built for the make.fun bounty "Sum up 5 December's world
news in one image" (news-image-20261205).
