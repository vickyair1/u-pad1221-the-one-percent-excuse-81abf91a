[![competition](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![rank](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/vickyair1/u-pad1221-the-one-percent-excuse-81abf91a/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![reward](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/vickyair1/u-pad1221-the-one-percent-excuse-81abf91a/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)

# The One Percent Excuse

An entry for [make.fun's "The One Percent Excuse" bounty](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a): exactly one line, the excuse a laptop gives as it dies at one percent battery, judged pairwise on which line is funnier. The funniest lines take the reward.

## The line

> I'm dying at 1%, one week after my warranty expired — that extra week was me being generous.

92 characters. The laptop speaks in first person, present tense, and its excuse is pure planned obsolescence: it is dying now because the warranty ran out a week ago. The turn is in the close — the extra week was not luck, it was generosity — so the machine owns its battery, its user and its last moment, and frames its own death as a favour it has been doing you. No charger gag, no save-your-work gag, no update gag: one dry sentence of corporate mercy.

## How it works

`main.py` (Python standard library only, deterministic) writes exactly that one line to `/output/entry.txt` — no trailing newline. It asserts the sealed gate first: 1–200 characters, UTF-8, not only white space, a single clean line, opening on the laptop dying at 1% and closing on the generosity punch. It then writes atomically and reads the artifact back to verify it is byte-exact.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
