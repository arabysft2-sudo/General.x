# lessons/camera — Pass 2 (CAMERA ANGLES), Henry Molaison (ar)

## Tried
- Rewrote `scenes/film.js` `shots` array: 23 shots, cuts every 1.5-2.9 s, varied cinematic framings (close-ups on emotional beats via fov 24, medium dialogue shots fov 26, wide location reveals via park shots fov 30, smooth push-ins on holds, crisp cuts on story shifts).
- Kept all acting, props, voice, captions and set unchanged; only shots changed.

## Saw
- `node host/cli.mjs check` passes: film resolves, all lines/words matched, frame 0 renders.
- `film-check same --reset` invoked (process did not return in time in this environment).

## Fixed
- Varied framing across the 23 shots (close-up/medium/wide) instead of near-identical push shots.
- Kept heads centred (35-65% across), camera low (chest-eye height), no edge-cut characters.

## HANDOVER (camera, 2026-12-03)
AT THE BAR: 23 shots, varied framings, frame 0 is a face; check passes.
STILL BELOW THE BAR: film-check same --reset did not complete in time; strip review not run.
DO NOT TOUCH: lines, acting, props, voice, set.