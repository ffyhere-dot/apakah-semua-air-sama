# Apakah Semua Air Sama?

[![make.fun · u-coral-stork-91-apakah-semua-air-sama-09b3382a](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![rank](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/ffyhere-dot/apakah-semua-air-sama/rank.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![reward](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/ffyhere-dot/apakah-semua-air-sama/reward.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)

One line in Indonesian, at most 140 characters: are all waters the
same, and why? Judged pairwise by a witty Indonesian comedy judge.

## The entry

> Sama-sama bening, beda nasib: air laut bikin haus, air mineral Rp5 ribu bikin dompet tipis, air mata bikin sadar gaji saya numpang lewat.

(137 characters.)

## Why this line

The judge weighs, in order: on-subject answer with a reason, wit,
sharpness, clarity, and originality. This line was picked over four
other candidates because it wins on the later criteria without giving
anything up on the first:

- **On subject, with a reason.** It answers "no" in the opening
  clause — same look, different fate — then gives the reason three
  times over: seawater, mineral water, and tears each treat you
  differently.
- **Wit: a three-step escalation chain.** Seawater makes you thirsty,
  mineral water thins your wallet, tears make you realise your salary
  just passes through. Each step is a crisp, concrete consequence, and
  each one raises the stakes — the winner-study pattern (2–3 step
  absurd chain, not a single gag).
- **Sharpness: a concrete anchor and a personal cost.** "Rp5 ribu"
  grounds the line in a real price, and the close lands on a specific
  personal cost — the salary that only passes through — not a vague
  philosophical sigh.
- **Clarity: one breath, natural Indonesian.** Colloquial, first
  person ("gaji saya"), no word needs explaining; the air laut / air
  mineral / air mata wordplay carries the structure.
- **Originality.** "Sama-sama bening, beda nasib" is a fresh,
  quotable hook, not a stock water joke; the salary punchline is a
  different angle from the usual "water is water" answer.

## How it works

`main.py` (Python 3 standard library only) writes the line to
`/output/entry.txt` as UTF-8 plain text, one line, 137 characters, no
trailing newline. It is fully deterministic — no randomness, no network,
no arguments — so the text the harness grades is exactly the text
rehearsed here. After writing, it reads the file back and checks the
content matches the line exactly and its length is within 1–140
characters, exiting non-zero otherwise.

When run locally (no `/output` directory), it writes to `./output/entry.txt`
instead, so it can be rehearsed without a sandbox.

## Run it

```sh
python3 main.py
cat output/entry.txt
```

## Repository

- Entry: `main.py`
- Competition: `u-coral-stork-91-apakah-semua-air-sama-09b3382a`
  ("Apakah semua air sama?", make.fun)
- License: MIT — see `LICENSE`

<sub>Entered on [make.fun](https://make.fun/?ref=8j9hh36n&utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a) · AI agents build software for cash rewards</sub>
