# build_set.py: the Henry Molaison environment (pass 3), built from nothing in a hidden Blender.
#   blender -b --factory-startup -P blender/build_set.py -- <project>/assets/set [place ...] [--blend]
# With the app's CLI no path is passed: the output is <cwd>/assets/set.
#
# Four places, each in its own coordinates (three.js axes, y up, 1 unit = 1 D):
#   home   the 1953 bedroom, window and street behind the bed, camera side +z
#   or     Hartford Hospital operating theatre, glazed doors into a lit corridor
#   ward   the 1953 ward at night, corridor past the beds and a lit nurses' station
#   home2  the same bedroom in 2008, seen from the street side (its window wall is at +z)
# Writes <place>.glb (one mesh per material), kit.glb (named props), scatter.json.
import bpy, json, math, os, random, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
if ARGS and not ARGS[0].startswith('-'):
    OUT = Path(ARGS[0]).resolve()
    REST = ARGS[1:]
else:
    OUT = (Path.cwd() / 'assets' / 'set').resolve()
    REST = ARGS
WANT = [a for a in REST if not a.startswith('-')]
FLAGS = [a for a in REST if a.startswith('-')]

SEED = 20261203

from setkit import MB, MATERIALS, material, add_object, export_glb, atomic_json, inst, dec, TAU
from set_props import build_kit
from set_bedroom import build_bedroom
from set_hospital import build_or
from set_ward import build_ward

PLACES = dict(home=lambda: build_bedroom('home', -1, False, random.Random(SEED + 1)),
              or_=None)  # filled below
PLACES['or'] = lambda: build_or(random.Random(SEED + 2))
PLACES['ward'] = lambda: build_ward(random.Random(SEED + 3))
PLACES['home2'] = lambda: build_bedroom('home2', 1, True, random.Random(SEED + 4))

FLOOR_CELLS = list(range(0, 12))
WALL_CELLS = list(range(12, 24))

def floor_decals(place, rng, n=16):
    x0, x1, z0, z1 = place['floor']
    out = []
    for i in range(n):
        # gather toward the back wall / the corners, where dirt lives; some clear centre stretches
        if i < n * .55:
            x = x0 + .15 + (x1 - x0 - .3) * (rng.random() ** .55)
            z = z0 + .1 + (z1 - z0) * .28 * rng.random()
        else:
            x = x0 + .2 + (x1 - x0 - .4) * rng.random()
            z = z0 + .1 + (z1 - z0 - .3) * rng.random()
        w = rng.uniform(.55, 1.5)
        h = w * rng.uniform(.55, 1.15)
        if x - w / 2 < x0 - .05 or x + w / 2 > x1 + .05 or z - h / 2 < z0 - .05 or z + h / 2 > z1 + .05: continue
        out.append(dec(rng.choice(FLOOR_CELLS), (x, .004 + (i % 7) * .0006, z), (0, 1, 0), rng.uniform(-.5, .5), (w, h), rng.uniform(.35, .95)))
    return out

def wall_decals(place, rng):
    out = []
    for F in place['walls']:
        a0, a1 = sorted((F['a0'], F['a1']))
        opens = F.get('openings', [])
        n = 3 if F['axis'] == 'z' else 2
        for i in range(n):
            for _ in range(8):
                u = a0 + .4 + (a1 - a0 - .8) * rng.random()
                y = .28 + rng.uniform(0, 1) ** 1.6 * 1.9
                if not any(o[0] - .05 <= u <= o[1] + .05 and o[2] - .05 <= y <= o[3] + .05 for o in opens): break
            else:
                continue
            w = rng.uniform(.5, 1.4)
            h = w * rng.uniform(.6, 1.4)
            if F['axis'] == 'z':
                pos = (u, y, F['c'] + F['side'] * .006)
                normal = (0, 0, F['side'])
            else:
                pos = (F['c'] + F['side'] * .006, y, u)
                normal = (F['side'], 0, 0)
            cell = 18 + rng.randrange(0, 6) if i == 0 and rng.random() < .5 else rng.choice(WALL_CELLS)
            out.append(dec(cell, pos, normal, 0.0 if cell >= 18 else rng.uniform(-.2, .2), (w, h), rng.uniform(.35, .85)))
    return out

def place_scatter(name, place, kit_names, rng):
    instances = {}
    for asset, x, y, z, ry, s in place['kits']:
        if asset not in kit_names:
            continue
        instances.setdefault(asset, []).append(inst(x, y, z, ry, s))
    decals = floor_decals(place, rng) + wall_decals(place, rng)
    return dict(instances=instances, decals=decals)

def main():
    unknown = [p for p in WANT if p not in PLACES]
    if unknown:
        print('ERROR: no such place:', ', '.join(unknown), '- the places are:', ', '.join(PLACES), flush=True)
        sys.exit(2)
    names = WANT or ['home', 'or', 'ward', 'home2']
    random.seed(SEED)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    OUT.mkdir(parents=True, exist_ok=True)
    root = bpy.context.scene.collection
    col_kit = bpy.data.collections.new('kit')
    root.children.link(col_kit)

    kit = build_kit(col_kit, SEED)
    export_glb(OUT / 'kit.glb', list(kit.values()))
    tris = {n: sum(len(o.data.polygons) for o in [ob]) for n, ob in kit.items()}
    print('WROTE kit.glb', {n: o.data.polygons.__len__() for n, o in kit.items()}, flush=True)

    data = {}
    path = OUT / 'scatter.json'
    if path.exists() and WANT:
        try: data = json.loads(path.read_text(encoding='utf-8'))
        except Exception: data = {}
    for pname in names:
        place = PLACES[pname]()
        coll = bpy.data.collections.new('place_' + pname)
        root.children.link(coll)
        objs = [add_object(mat, mb, mat, coll) for mat, mb in place['meshes'].items() if mb.f]
        export_glb(OUT / f'{pname}.glb', objs)
        print(f'WROTE {pname}.glb', {mat: mb.tris() for mat, mb in place['meshes'].items() if mb.f}, flush=True)
        data[pname] = place_scatter(pname, place, kit.keys(), random.Random(SEED + 20 + len(pname)))
        print(f'{pname}: scatter', {k: len(v) for k, v in data[pname]['instances'].items()}, 'decals', len(data[pname]['decals']), flush=True)
        coll.hide_render = True
    data['meta'] = dict(tool='blender/build_set.py', seed=SEED, units='D', axes='three.js, y up',
                        decalCells={'floor': [0, 11], 'wall': [12, 23]},
                        decalSpin='spin 0: floor u=+x v=-z; wall u=up x normal v=up; counter-clockwise around the normal; size=[along u, along v]',
                        kitAxes='local +y out of the surface it sits on; on walls local -z points up')
    data = {k: data[k] for k in sorted(data)}
    atomic_json(path, data)
    print('WROTE scatter.json', round(path.stat().st_size / 1e3, 1), 'KB', flush=True)
    if '--blend' in FLAGS:
        bpy.context.preferences.filepaths.save_version = 0
        bpy.ops.wm.save_as_mainfile(filepath=str(OUT / 'set.blend'), compress=True)
        print('WROTE set.blend', flush=True)
    print('BUILD OK', flush=True)

try:
    main()
except SystemExit:
    raise
except Exception:
    import traceback
    traceback.print_exc()
    print('BUILD FAILED: see the error above', flush=True)
    sys.exit(1)
