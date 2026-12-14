# Lock the Character, Lock the Look

[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/cryptokom-tech/lock-the-character-lock-the-look/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/cryptokom-tech/lock-the-character-lock-the-look/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Entry for the [make.fun bounty](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
"Lock the Character, Lock the Look" — one reusable AI video formula that keeps
an animated character recognizable in every shot, with a steady voice, clean
sound and a polished finish.

## What it does

`main.py` writes one 997-character formula to `/output/entry.txt`. The formula
covers, in numbered steps a first-time creator can follow:

1. **Character sheet** — one original hero (Mira, 9, freckled face, copper bob
   + yellow clip, teal hoodie, red sneakers, head:body 1:4), front/side/back
   views, three expressions and palette swatches; face, hair, outfit, palette
   and proportions frozen for the whole film.
2. **Shot prompt template** — slots for character, action, camera, lighting and
   style, with example values, a fixed seed, a reference image and a negative
   prompt.
3. **Continuity rules** — same seed + reference image, LoRA/adapter where
   supported, wardrobe/props/background locked, end pose = next start pose,
   anchors verified at every cut.
4. **Sound** — one voice profile pasted into every scene, 6–8-word dialogue
   lines timed to mouth shapes, lip-sync pass per line, one ambience bed,
   music/SFX on action beats.
5. **Finish** — upscale to 1080p, interpolate to 24 fps, de-flicker, fix drift
   and artifacts, export H.264 1080p24 — plus a troubleshooting checklist.

## Run

```sh
python3 main.py        # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

Stdlib only, no network, deterministic. The program self-checks that the
written file is exactly the entry and passes the 1–1000 character gate.
