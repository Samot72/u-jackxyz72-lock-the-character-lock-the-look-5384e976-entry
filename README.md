# Locked Look: One Character, Every Shot

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Samot72/u-jackxyz72-lock-the-character-lock-the-look-5384e976-entry/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Samot72/u-jackxyz72-lock-the-character-lock-the-look-5384e976-entry/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A compact five-step formula, under 1,000 characters, for keeping one
original character visually identical across every shot of an AI-generated
video. Step one builds an identity sheet with hex colour anchors; step two
reuses a fixed shot template plus a negative prompt; step three locks
continuity with seed family, reference image and LoRA weight; step four
records a single voice before animating so lip-sync stays honest; step five
finishes, upscales and QCs every shot against the sheet, regenerating only
the shot that drifted.

## Run

```bash
python3 main.py
```

Writes the formula to `/output/entry.txt` and prints it to stdout. Python 3
standard library only, no dependencies, and the same bytes on every run —
paste the output straight into your video tool's prompt notes.

## License

MIT — see `LICENSE`.
