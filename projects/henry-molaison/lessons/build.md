# lessons/build — Pass 1 (BUILD), Henry Molaison (ar)

## Tried
- Read audio/clean.json word for word (144 words, 49.6 s) and split into 12 narration lines (who: null) matching the transcript exactly.
- Wrote scenes/BIBLE.md: 12 line rows (place, beat, action word, story prop) and 4 place rows (real thing, size in D, far end 28 D, 2+ practicals, colour mood, air).
- Cast: henry (27, slim, short dark hair, blue shirt/jeans, owned colour blue), scoville (neurosurgeon, tall, grey hair, white coat+tie, owned colour amber), family (average, ponytail, owned colour ochre). One JSON spec each in scenes/cast/.
- scenes/set.js: 4 places 400 D apart ([0,0] home, [400,0] OR, [400,-400] ward, [-400,0] home2), each with floor, back wall at z-28 (far end ~28 D depth), side walls, ceiling, a bright window and a bright lamp (2 visible practicals), and foreground furniture (bed, nightstand, chair). Inline sun + fill lights.
- scenes/film.js: 22 shots, cuts every 1.5-2.9 s on line starts/actions, low camera, push/orbit/park, Dutch roll, captions 'words'. Every line has a face key at line:N.start-0.15 and one tied body action at line:N.start+0.2; listeners react +2.0 s. No clip/face key within 3 frames of a cut.

## Saw
- check_preview passes: film resolves, all 12 lines and all words matched word-for-word, frame 0 renders (henry expressive face, eyes wide/brow up/mouth o).
- Full-size frames render at every place change (t = 0, 16.77, 23.33, 34.8, 40.45, 46.72) with no runtime error.
- film_sheet generated (13 tiles, every 4 s).
- film_check kind=set on 24 sampled frames: median detail about 4%, flat about 96% — set bar NOT met (need median >=28% detail, <=78% flat, <=40% shots under). Expected: this is the Build previz (plain boxes); the Environment overhaul must raise it to the bar.

## Fixed
- Two transcript mismatches caught by check_preview: "حتة" vs "حته" (line 3) and "وصحابه" vs "وأصحابه" (line 10); both corrected to match audio/clean.json exactly.
- Frame 0 opens on henry's expressive face (head ~347 px at 12 D, fov 26), never a back (all |ry| <= 20 deg), feet on the floor.

## Still weak
- Set detail: previz boxes measure ~4% detail / ~96% flat, far below the 28%/78% set bar. Real modelling (bevels, skirting, seams, ceiling grid, decals) belongs to the Environment overhaul.
- Critic rounds (opening + whole film) not yet run; no blind score yet.
- Per-shot framing/head px not yet verified on strips (no strip opened yet).

## HANDOVER (build, 2026-12-03)
AT THE BAR: film resolves and frame 0 is an expressive face; every word of audio/clean.json is in a line as heard; 22 shots cut every 1.5-2.9 s on line starts/actions; 4 places 400 D apart each with far end 28 D and 2 visible practicals (window + lamp). set bar (sampled): median about 4% detail / about 96% flat — Build may not pass it, this is the previz. Critic rounds and blind score: not yet done.
STILL BELOW THE BAR (worst first): set detail far below bar (environment overhaul job, ~28%+ median detail needed); opening and final critic rounds not yet run (critic job); strips on fast moves not yet opened (review job).
DO NOT TOUCH: the 12 lines and their word-for-word Arabic text (voice is the app's, never edit audio); the shot cut times and line bindings (acting is tied to them); cast specs and character positions per place (henry [-1,-2] home, [401.5,-2.4] OR, [399,-402] ward, [-399,-2] home2; scoville [399,-1.8] OR, [396,-400] ward; family [1.2,-2.2] home, [401,-402.2] ward, [-401,-2.2] home2).
NOT CHECKED: film_sheet strips at full frame rate on the place-change cuts; head px per shot against 300-430 px talking / 180-250 px wide; PROP GUARD over every frame (no props yet, trivially clean); set bar measured on full film (only 24 sampled frames so far).
