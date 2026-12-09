# Pinned Instagram Videos — Build Notes
Generated: 2026-11-30, draft only, nothing published.

## Files
| File | Duration | Size |
|---|---|---|
| hook.mp4 | 11.90 s | ~110 KB |
| zell-am-see.mp4 | 34.80 s | ~326 KB |
| three-laws.mp4 | 22.60 s | ~TBD |
| hook-cover.png | 1080×1440 | ~41 KB |
| zell-cover.png | 1080×1440 | ~33 KB |
| laws-cover.png | 1080×1440 | generated from static frame |

## What is unverified / needs Ed

1. **PHOTO = None (zell-am-see.mp4, scene 4)** — a photo slot is reserved for the Zell am See moment. If Ed has a photo (reMarkable, the lake, the night), drop it into the script and re-render that scene. The placeholder box is clearly labelled.

2. **Attention proof number** — "leverage on my attention" is shown with label "not measured yet" (verbatim from the locked story; no invented number was used). When Ed has a defined, current number, replace the sub-label.

3. **100 founders / 13 so far (Direction)** — these numbers are from MEMORY.md (2026-11-30). Verify currency before publishing; the script shows them verbatim.

4. **Loop typewriter (zell-am-see.mp4, scene 2)** — "reason → act → look → reason again ↺" rendered as mono typewriter over ~4.4 s. The term "ReAct" from the locked scene paper is interpreted into natural English; no paper name is cited in the video.

5. **Mark animation (zell-am-see.mp4, scene 6)** — the cliff mark draws in over ~4 s alongside the final tagline. At the spot-check frame it shows the first stroke. Full draw completes before scene fade.

6. **Voice** — all three videos are silent. Ed adds voiceover. Natural pauses are built in: 1.8–3.0 s hold per beat, 0.4 s scene fade.

## Motion language compliance
- Machine voice: JetBrains Mono, instant appear (`.sys`). ✓
- Human voice: EB Garamond, wipe from left over 0.9 s cubic in-out (`.a`). ✓
- Hairlines: wipe from left with same clip-path. ✓
- Orange dot: Friction → "UTMB score toward 800 ●" (goal Ed set). Direction → "100 founders ●" (target Ed set). No orange elsewhere. ✓
- Pulse trace: SVG polyline drawn from left via stroke-dashoffset over 2.5 s. ✓
- No shake, bounce, pop, slide-up, glow, shadow, boxes, gradients. ✓
- One element moves at a time (typewriter or wipe or trace, never simultaneous). ✓

## Re-render
Run from the pinned/ directory:
```
cd /root/.openclaw/workspace/agentic-living/instagram/pinned
python3 hook.py
python3 zell.py
python3 laws.py
```
Spot-check any video with `SHOTS="1.0,4.5,8.0" python3 hook.py` (comma-separated absolute seconds).

## v2 (2026-11-30 07:36, after Ed's feedback "boring" + "logo disappears and comes back")
Sources: `v2/engine.py` (shared), `v2/hook2.py`, `v2/laws2.py`, `v2/zell2.py`. Previous versions: `*_v1.mp4`, `*-cover_v1.png`.
Cause of the logo break (confirmed in v1 code): footer was copied into every scene and every scene faded to blank paper.
Changes: one persistent footer and one persistent hairline for the whole video; text changes in place; machine labels change instantly; soft-edge line-by-line wipes; erase accelerates so no blank gap; bigger type hierarchy; PNG frames, H.264 crf16, 30 fps.
Checks (on source PNG frames): footer region pixel-identical in all frames of all three videos; mid-video near-blank (text area empty, footer/hairline/label still on screen) at most 0.13 s; only the first 0.5 to 0.63 s of each video is the hairline drawing in.
Sizes: hook 13.0 s 181 KB, three-laws 24.2 s 350 KB, zell-am-see 37.8 s 628 KB.
Flag: `FOUNDERS` in `v2/laws2.py` (default False) shows "100 founders / 13 so far" (UNCONFIRMED). Zell has no photo slot. Zell now includes the locked sentence "So since March I am living the answer, as an experiment." (was missing in v1).
Unverified: Instagram UI overlay (top 220 / bottom 340 px) on a real phone; footer sits at bottom 110 px, so Reels UI may cover it in the Reels view (grid and profile show it).

## three-laws v3 (14:50)
laws4.py render, 22.2 s, Quellen movement/index.html + loop.js, Szenen Null/Beine/Meer/Woerter. Footer pixelgleich. Cover: Frame bei ca. 3 s.

## Thumbnail rule (Ed 2026-12-07)
Grid thumbnails are about 190 px wide on a phone (3:4 center crop of the 9:16 cover). Cover text must be 120 px or larger on a 1080 px canvas, 4 lines max, everything inside the center band y 240 to 1680. Check at 187 px width before sending. Hook cover v2: cover-v2/hook-cover-v2-1080x1920.png (build_cover.py). Ed sets it in Instagram: Edit reel, Cover, Add from camera roll.
