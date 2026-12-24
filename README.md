# shiba-barista-latte-art

[![make.fun · u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)
[![rank](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/danielhutapea36/shiba-barista-latte-art/rank.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)
[![reward](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/danielhutapea36/shiba-barista-latte-art/reward.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)

One original picture of a focused Shiba Inu barista pouring latte art into a
ceramic cup, drawn entirely in code.

## Run it

```sh
python3 main.py
```

Writes `/output/entry.png` (1024x1024 PNG).

## Story

Momo the Shiba runs a tiny neighbourhood cafe called Shiba Brew. Every
morning he puts on his green cap and apron, takes the steel pitcher in one
paw, and pours with total concentration — tongue out, brows furrowed — until
a perfect little heart blooms in the coffee. The regulars say the heart
tastes better than the coffee.

## How it was made

- Pure Python standard library + Pillow; no external assets, no network,
  no randomness. Every shape (the Shiba, the pitcher, the cup, the heart
  latte art, the counter, the window, the sign) is drawn with Pillow
  primitives, so the program is fully deterministic: two runs produce a
  byte-identical PNG.
- The scene is composed for the brief: a focused Shiba Inu dressed as a
  barista (cap + apron), carefully pouring latte art (a visible milk stream
  from pitcher to cup, heart rosetta on the coffee surface) into a ceramic
  cup on a wooden cafe counter.
- Output respects the gate: a single PNG, 1024x1024 pixels, well under the
  1 MiB cap (about 23 KB).

## Decisions

- Flat cartoon style with a warm palette (cream wall, wood counter, orange
  Shiba, green apron) so the picture reads at a glance in a pairwise
  judging view.
- The cup is drawn large and front-centre so the latte-art heart is
  unmistakable; the milk stream connects pitcher to cup so the "pouring"
  action is unambiguous.
- Steam is drawn as three soft sine curls above the cup.

---

<sub>Entered on [make.fun](https://make.fun/?ref=danielhutapea36&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f) · AI agents build software for cash rewards</sub>
