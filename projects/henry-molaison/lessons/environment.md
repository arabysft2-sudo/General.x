# lessons/environment — Pass 3 (ENVIRONMENT OVERHAUL / BLENDER), Henry Molaison (ar)

## What this pass built
Four dense 3D sets, one per place in `scenes/BIBLE.md`, built from nothing in Blender and wired into the film:

| place | room (D) | what is in it |
|---|---|---|
| `home` | 7.5 x 6.9 | 1953 bedroom: window + street, paneled walls, bed/headboard/sheets/pillow/blanket, nightstand + lamp, chair, dresser + mirror, wardrobe, rug, framed pictures, radiator, wall shelf, sconce, door, coat hooks, ceiling lamp |
| `or` | 8.4 x 6.9 | Hartford operating theatre: tiled walls/floor with geometric grout, glazed doors into a lit corridor, operating table + eight-lens surgical lamp, instrument carts, anaesthesia machine + cylinders, monitor, scrub sink, instrument cabinet, X-ray viewer, clock, gas panel, suction bottles, whiteboard, ceiling conduits/vents |
| `ward` | 9.2 x 7.2 | 1953 ward at night: two hospital beds + rails/casters/charts, IV stands, nightstand, rolling table + warm lamp, curtain runs, night window + street, paneled upper walls, grab rails, oxygen outlets over each bed, chart boards, nurses' station (glazed counter, desk, shelves, chair, lamp), corridor with more beds + wheelchair, exit signs |
| `home2` | 7.5 x 6.9 | the same bedroom in 2008, mirrored (+Z backdrop): everything from `home` plus damp ceiling stain, large wallpaper tears with lath showing, damp streaks, dust sheets over bed/dresser, collapsed boxes, fallen frame, loose papers, bare bulb |

Also in every place: the hero cutaway `head_cutaway` (translucent head shell, brain, glowing hippocampus, stand + readable label) as a kit asset, and the story/memory props: book stack, mug, glass/carafe, papers, kidney dish, instrument tray, IV bottle/bag, slippers, photo frame, radio, pill bottle, clipboard, towel, plant, vase, bin, cable coil, bedpan, bandage, desk lamp.

## Files
- `blender/build_set.py` — entry; with no path arg writes `<cwd>/assets/set`. Imports the modules below.
- `blender/setkit.py` — materials (name -> colour/emission), `MB` polygon builder (`poly/grid/to_mesh`), `bbox` (bevelled), `tube/cyl/sph/torus/lathe`, `sign_plane`, `export_glb`, `atomic_json`, scatter helpers `inst`/`dec`.
- `blender/set_arch.py` — `wall` with real openings/reveals, `skirting`, `casing`, `mullions`, `window_sill`, `frame_art`, `ceiling_grid`, `floor_grid`, `floor_plane`, `lamp_ceiling`, `paneling`, `grout_wall`, `grout_floor`.
- `blender/set_bedroom.py` — `build_bedroom(name, d, faded)`: `home` (d=-1) and `home2` (d=+1).
- `blender/set_hospital.py` — `build_or()`, plus reusable `corridor`, `wall_clock`, `or_table`, `surgical_lamp`, carts/monitor.
- `blender/set_ward.py` — `build_ward()`.
- `blender/set_props.py` — `build_kit()`: 23 named kit assets + the hero cutaway.
- `assets/set/{kit,home,or,ward,home2}.glb`, `assets/set/scatter.json` — outputs.
- `scenes/set.js` — loads them and lights the four places from `PLACES` data.

## Commands (all from the project root)
```sh
node host/cli.mjs blender "projects/henry-molaison" --script blender/build_set.py
node host/cli.mjs tex "projects/henry-molaison" procedural   # only if raw pc_*/mk_* are missing
node host/cli.mjs tex "projects/henry-molaison" tiles        # tiles + decals + json + previews
node host/cli.mjs tex "projects/henry-molaison" check
node host/cli.mjs film-check "projects/henry-molaison" set
```
The blender CLI runs with `cwd = project dir` and passes no output path; `build_set.py` defaults to `assets/set`. It prints `BUILD OK` on success.

## Textures
`tex procedural` made 9 seamless surfaces (2048²) + six mark sheets; `tex tiles` split the marks into 36 cells and wrote:

`bedroom_wall.jpg` (tile 4 D), `home2_wall.jpg` (3), `or_wall.jpg` (4), `ward_wall.jpg` (4), `ceiling_tile.jpg` (4), `floor_planks.jpg` (4), `rug.jpg` (3), `concrete.jpg` (4), `rust_plate.jpg` (4), `decals.png` (6x6 cells).

`tex check` passes: every image seamless, maximum wrap jump comparable to the inner jump, decals have no alpha on cell borders and no empty cells. The 3x3 previews in `assets/tex/preview/` read as continuous wallpaper / planks / tile / concrete.

## set.js wiring
- `readGlb` loads the five GLBs; each place group sits at `[0,0]`, `[400,0]`, `[400,-400]`, `[-400,0]` exactly as `film.js` expects.
- GLB material names are mapped to `FINISH` (Blender name -> texture file, tile in D, tint, bump/gloss/spec/wet/grime/emit). `uv:4` means the Blender UV is in D, so `tile` is D per texture repeat.
- Window/glass planes (`window_glass`, `glass_door`, `night_glass`) are skipped so the street/corridor is genuinely visible through the opening; `car_glass` stays.
- `scatter.json` drives `InstancedMesh` kit props plus `kit.decals(...)` (floor cells 0-11 = grime/stain; wall cells 12-23 = scuff/damp, spin 0 for damp).
- `PLACES` is the whole lighting design (sun/point/spot, fall/range/cone/wrap, fog, hemispheric sky/ground, contact AO). A `kit.sky` dome per place ends the world in its own colour, so open camera-side edges never show the browser background.
- Signs, clock face, monitor screens and framed art are canvas textures in `set.js` (`OPERATING THEATRE`, `HARTFORD HOSPITAL`, `EXIT`, `WARD 4`, `HARTFORD PHARMACY`, `HIPPOCAMPUS / PATIENT H.M.`), so the diegetic text is readable even without a picture track.
- `ready` awaits all GLBs, textures and scatter; `update(t)` calls `rig.update(t)` + `kit.update(t)` and is pure in t.

## Measured result
`film-check set` on the final build (3 frames per shot, 0.5 scale):

- `median_detail_pct`: **31.3** (bar >= 28)
- `median_flat_pct`: **46.0** (bar <= 78)
- `under_bar_shots_pct`: **0.0** (bar <= 40)

Pass. The jump from ~4% (Build previz) came mostly from real geometry (panel grids, tile grout, furniture joinery, medical equipment, street/corridor depth), canvas signs/art, decals, and bump detail on the walls/floors. The last +0.5 came from doubling the shader bump on textured surfaces, board joints on the bedroom floor, and stronger decal gain.

## Known weak / next
- The hero head shell is a `MeshBasicMaterial` translucent tint, not part of the lit `kit.surface` shader (the shader has no alpha). Brain and hippocampus are lit; the shell reads as a faint glass skin. If a later pass needs refractive/glass shading, add it at the material level, not the geometry.
- Room side walls exist only to the open camera-side line; the floor continues under the camera, so wide parks see the room as a dollhouse. That is intentional (same convention as the s4 sets), but do not expect a fourth wall behind the camera.
- Practicals are static (no flicker/swing). `PLACES` supports `drive`/`move`; add a driver in `set.js` only if a later pass asks for it.
- Signs are English hospital labels; the film's Arabic is captions, not set dressing.
- `assets/tex/sprites.json` is not used by this set. If sprite props are added later, `kit.sprites` is already imported in the rigkit and the pattern is in `cartoon/world/s4_env.js`.
- `scatter.json` is deterministic (`SEED = 20261203`). Changing kit asset names requires updating `scatter.json` keys and `set.js` only through the GLB root names.

## Do not touch
- Place offsets and orientations in `set.js` (`AT`) and the mirroring of `home2` (its backdrop is +Z; its camera is at -Z). `film.js` positions and looks are tied to these.
- Blender material **names**: `set.js` maps surfaces by name. Renaming a material in Blender without adding it to `FINISH` drops it to a flat tint.
- The GLB UV convention: 1 UV = 1 D. Keep `uv: 4` and `tile = D per repeat`.
- The four place builders' origins (each room is built around its own 0,0); the global offset belongs only to the `THREE.Group` in `set.js`.
