# Locked Look: One Character, Every Shot

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Samot72/u-jackxyz72-lock-the-character-lock-the-look-5384e976-entry/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Samot72/u-jackxyz72-lock-the-character-lock-the-look-5384e976-entry/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A reusable AI-video formula (984 characters) that keeps the same animated
character recognizable across scenes, shots, expressions and poses — and
keeps one voice constant from first line to final export.

The formula is five locked steps: an identity sheet with concrete anchors
(face, hair, skin, outfit and palette as hex values, proportions, signature
prop — illustrated with an original character, Pip), a fill-in shot template
with a negative prompt, continuity rules (seed family, reference image /
LoRA / adapter, fixed wardrobe, prop and set, first/last frames), a sound
block (one voice profile, dialogue recorded before animation, phoneme
lip-sync, ambience and ducked music levels), and a finish/QC pass (upscale,
frame interpolation, deflicker, inpainting, export and loudness settings,
plus a drift checklist that regenerates only the failing shot).

## Run

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies; Python 3 standard library only. The output is a single
text file, deterministic on every run.

## License

MIT — see `LICENSE`.
