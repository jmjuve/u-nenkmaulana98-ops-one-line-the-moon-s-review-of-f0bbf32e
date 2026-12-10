# One Line: The Moon's Review of Earth

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/jmjuve/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/leaderboard)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/jmjuve/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)

The Moon's one-line review of Earth after four billion years — for the
[make.fun bounty](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e).

## Entry

> Four billion years I pulled your tides, and the only time you all look up together is when I step in front of the Sun.

(118 characters — gate is 1–140, one line.)

The sting is the eclipse: four billion years of unpaid tide-pulling,
and the only moment the whole planet looks up together is when the
Moon blocks the Sun — the one act only the Moon can do, and the one
time Earth finally pays attention.

## How it works

`main.py` holds the entry text, validates it against the gate (1–140
characters, single line), and writes it to `/output/entry.txt`. After
writing, it reads the file back and fails if the bytes differ from the
validated line, so a partial write can never ship a wrong artifact. Run it with:

```sh
python3 main.py
```

Deterministic — the same output on every run. Python 3, standard
library only, no network.

## License

MIT — see [LICENSE](LICENSE).
