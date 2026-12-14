"""Locked Look: emit the character-consistency formula to /output/entry.txt.

The formula is deliberately short enough to paste into prompt notes and
follow shot by shot, so the same character survives every scene.
"""

import os

FORMULA = """LOCKED LOOK - one character, every shot
1 SHEET first. Pip (original): round face, copper bob #B45A32, teal eyes #1F7A72, mustard coat #E3A72F, navy scarf #22355C, 3-heads-tall, brass key. Front/side/back + 6 expressions; the sheet rules.
2 SHOT: "[sheet ref] Pip + [action] + [place], [wide/medium/close], 35mm, window light, flat gouache, thick outline." Negative: extra fingers, new outfit, changed hair, text, morphing face.
3 CONTINUITY: same seed family; sheet as reference every shot (LoRA/adapter if supported, 0.7); coat/scarf/key fixed; reuse set plates; last frame -> next first; cut on movement.
4 SOUND: one voice (warm alto, slight rasp, 150 wpm); record dialogue BEFORE animating; phoneme lip-sync; room tone; music -18 dB under speech; max 3 SFX/shot.
5 FINISH/QC: upscale x2, 12->24 fps, deflicker, inpaint hands/props, 1080p H.264, -14 LUFS. Shot vs sheet: any face/hair/outfit/prop drift = regenerate that shot only. Trouble: flicker=lower motion; drift=raise ref weight."""


def main() -> None:
    # Deterministic: same formula bytes on every run.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FORMULA + "\n")
    print(FORMULA)


if __name__ == "__main__":
    main()
