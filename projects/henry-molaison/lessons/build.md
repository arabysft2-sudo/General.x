# H.M. — Pass 1 Build — HANDOVER

## What was built
- Film `scenes/film.js`: 49.600 s, 144 words, 4 lines (narrator), 1488 frames @ 30 fps.
  Cast: henry, scoville, nurse (built-in), mother. One place: a 1950s hospital ward
  (description-object set). Camera: slow push-in only, one shot per line (araby's direction).
- Cast specs: `scenes/cast/henry.json`, `scoville.json`, `mother.json` (nurse = built-in).
- BIBLE: `scenes/BIBLE.md`.
- Alignment: `audio/clean.json` rebuilt from the LOCKED word timestamps (144 words,
  all matching the locked script via the engine's vtok — verified "ALL MATCH").
  `audio/clean.wav` restored to the untrimmed 49.600 s voice (align's voice_trim had cut
  it to 39.77 s and Whisper base garbled the transcription to 120 wrong words).
  See the align note in the production report.

## Verified
- `check` passes: dur 49.6, N 1488, fps 30, 1080x1920, 4 chars, 4 lines, 144 words matched.
- `sheet` (every 2 s, 25 tiles) reviewed: all 4 characters render, faces/expressions
  change per line, Arabic captions correct and timed, story beats read.
- Staging fixes applied and re-verified: Henry stands on the floor (not on the stool);
  look targets made frontal (faces no longer turn away); shot 4 pulled back so Mother
  and Henry do not overlap.

## Known cosmetic items (not blockers)
- The red stool sits behind Henry's legs in shots 1-3 (it is a set prop at [0.5, 0];
  Henry stands at [0.5, 1]). It reads as furniture, not a defect.
- The ward is a description-object previz set (Pass 3 will replace it with a Blender set).

## HANDOVER
Pass 1 Build is complete and verified. The film loads, renders, and reads correctly.
Next: Pass 2 Camera (already done — see lessons/camera.md), then Pass 3 Environment.
