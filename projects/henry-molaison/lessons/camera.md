# H.M. — Pass 2 Camera angles — HANDOVER

## Instruction set
Araby named the camera for H.M.: ONE movement for the whole Short — slow push-in only.
No whip-pan, no crash zoom, no Dutch tilt, no orbit. Variation comes from framing
(CLOSE / MEDIUM / two-shot) and character blocking, never from the camera move.
One-line idea: the camera creeps in on Henry, never looking away, as his memory slips
away — a slow push-in that mirrors the narrowing of his world.

## Shots (all `push`, hard cuts on line starts)
1. 0 – line:1.end (0–9.95 s): CLOSE on Henry, push 8.5 D → 6.5 D, fov 26.
2. line:2.start – line:2.end (10.58–22.79 s): MEDIUM on Henry + Scoville, push 11 D → 9 D.
3. line:3.start – line:3.end (23.33–34.12 s): MEDIUM on Henry (confused), push 9.5 D → 7.5 D.
4. line:4.start – 49.6 (34.80–49.6 s): two-shot on Henry + Mother, push 13 D → 11.5 D, fov 26.

## What changed in this pass
Only `shots` (camera) changed. Characters, acting, props, voice, captions and the set
are exactly as in Pass 1. The film still opens on a face (Henry close-up, shot 1).
All 4 shots look along the set's depth (space behind the faces: bed, wall, window).
No fast moves, whips or seams (all pushes), so no strip checks were needed.

## Verification
- `check` passes after the camera work (dur 49.6, N 1488, 4 chars, 4 lines).
- `sheet` (every 2 s, 25 tiles) reviewed: the push-ins read, faces stay big and in
  frame, Mother + Henry two-shot no longer overlaps, no face turns away.
- `film-check same`: BLOCKED by render speed (see below). Baseline was NOT saved.
  The CLI bug that crashed every film-check ("Cannot access 'size' before
  initialization", size declared after the film-check branch) was fixed locally in
  `host/cli.mjs` (declarations moved earlier, `node --check` SYNTAX_OK, NOT pushed
  to GitHub). After the fix, `film-check same --reset` rendered 141 frames in 900 s
  then was killed by timeout — see the render-speed blocker.

## BLOCKER — render speed (measured)
`__czFrame` takes ~15 s per frame at 1080x1920 (PNG or JPEG — the bottleneck is the
SwiftShader software WebGL render + readback, not the encoding). Measured: 5 frames
in 91.5 s via `frames`; per-frame 15.2–17.9 s via direct timing. At this rate:
- film-check `same` (600 frames) = ~2.5 hours; it timed out at 900 s (141 frames).
- A 1080p export (1488 frames) = ~6.4 hours.
- A 2K export (1440x2560, ~1.78x pixels) = ~10–12 hours per export.
Two 2K exports (captioned + clean) = ~20–24 hours. Not feasible in-session.
This blocks Pass 2's `film-check same`, all later film-checks, and the final export.

## HANDOVER
Pass 2 Camera is complete as far as the camera itself goes (shots written, verified
on the sheet, film opens on a face, depth in every shot). The `film-check same`
machine check could NOT complete (render speed). Pass 3 Environment and the export
are blocked on the render-speed decision: a faster render path (a machine with a
real GPU, or the fleet/GitHub Actions render) is needed, or araby accepts a
~10–12 hour background render per 2K export.
