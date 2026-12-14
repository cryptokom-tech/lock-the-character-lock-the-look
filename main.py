"""Lock the Character, Lock the Look — make.fun entry.

Writes one reusable AI video formula (997 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only, no network, deterministic.
"""

import os

ENTRY = (
    "LOCK THE CHARACTER, LOCK THE LOOK. "
    "1 SHEET: one original hero \u2014 Mira, 9, freckled face, copper bob, "
    "yellow clip, teal hoodie, red sneakers, head:body 1:4. "
    "Render front/side/back, happy/sad/angry, palette swatches. "
    "Freeze face, hair, outfit, palette, proportions. "
    "2 SHOT PROMPT: '[CHAR] [ACTION] [CAMERA: close-up, eye level] "
    "[LIGHT: golden hour] [STYLE: soft 3D], seed 7, ref image on; "
    "NEG: extra limbs, morphing face, outfit change'. "
    "3 CONTINUITY: same seed + ref image; LoRA/adapter if supported; "
    "same wardrobe/props/background; end pose = next start pose; "
    "verify anchors each cut. "
    "4 SOUND: voice profile (age 9, bright pitch, quick pace, neutral accent), "
    "pasted into every scene; 6-8-word lines timed to mouth shapes; "
    "lip-sync pass per line; one ambience bed; music/SFX on action beats. "
    "5 FINISH: upscale 1080p, interpolate 24fps, de-flicker, fix drift/artifacts, "
    "export H.264 1080p24. "
    "FIX: face drifts->raise ref weight; voice shifts->re-paste profile; "
    "flicker->lower denoise + re-interpolate."
)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# The gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> None:
    try:
        os.makedirs(OUT_DIR, exist_ok=True)
    except OSError:
        # The grader always provides /output; fall back only for local runs.
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    else:
        out_dir = OUT_DIR
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp, path)
    # Self-check: the file must be exactly the entry and pass the gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt differs from ENTRY"
    assert MIN_CHARS <= len(written) <= MAX_CHARS and written.strip(), "gate failed"


if __name__ == "__main__":
    main()
