# set_props.py: the small assets (kit.glb) for the Henry Molaison set: real objects people left in the rooms,
# plus the hero cutaway head. Each root sits on y 0 at the origin, local +y up.
import math
from setkit import MB, add_object, bbox, cyl, cyl_y, tube, torus, sph, lathe, quad, sign_plane, TAU

def build_kit(coll, seed=20261203):
    kit = {}
    def put(name, parts):
        """parts: [(material, MB), ...] -> one root object (joined), one primitive per material."""
        import bpy
        objs = [add_object(name + '_' + mat + str(i), mb, mat, coll) for i, (mat, mb) in enumerate(parts) if mb.f]
        if len(objs) == 1:
            objs[0].name = name
            kit[name] = objs[0]
            return
        bpy.ops.object.select_all(action='DESELECT')
        for o in objs: o.select_set(True)
        bpy.context.view_layer.objects.active = objs[0]
        bpy.ops.object.join()
        objs[0].name = name
        kit[name] = objs[0]

    # ---- books: three worn volumes, one open
    m1, m2, m3 = MB(), MB(), MB()
    for i, (w, d, h, y) in enumerate(((.52, .36, .1, 0), (.47, .33, .085, .105), (.42, .3, .075, .195))):
        bbox((m1, m2, m3)[i], -w / 2, w / 2, y, y + h, -d / 2, d / 2, b=.008)
        bbox((m1, m2, m3)[i], -w / 2 + .01, w / 2 - .01, y + h, y + h + .012, -d / 2, d / 2, b=.004)
    put('book_stack', [('kit_red', m1), ('kit_green', m2), ('kit_paper', m3)])

    # ---- mug
    m = MB()
    lathe(m, [(.13, 0), (.14, .02), (.15, .3), (.13, .32)], (0, 0, 0), 18)
    torus(m, (.18, .19, 0), 'x', .075, .018, 18, 6, a0=-1.4, a1=1.4)
    put('mug', [('kit_ceramic', m)])

    # ---- glass of water: a tumbler with water in the bottom half
    g, w = MB(), MB()
    lathe(g, [(.11, 0), (.105, .02), (.12, .34), (.115, .35)], (0, 0, 0), 16)
    lathe(w, [(.095, .02), (.1, .17)], (0, 0, 0), 16)
    put('glass_water', [('kit_glass', g), ('kit_glass', w)])

    # ---- carafe + tumbler set
    c, w = MB(), MB()
    lathe(c, [(.16, 0), (.2, .12), (.18, .45), (.1, .52), (.09, .6)], (0, 0, 0), 18)
    lathe(w, [(.13, .03), (.15, .28)], (0, 0, 0), 18)
    put('carafe', [('kit_glass', c), ('kit_glass', w)])

    # ---- loose papers
    m = MB()
    for i in range(5):
        y = i * .006
        bbox(m, -.24 + .02 * i, .24, y, y + .004, -.32, .32, b=.003)
    put('papers', [('kit_paper', m)])

    # ---- kidney dish: a shallow steel bowl
    m = MB()
    lathe(m, [(.1, 0), (.24, .04), (.3, .13), (.29, .14)], (0, 0, 0), 22)
    lathe(m, [(.08, .01), (.22, .05)], (0, 0, 0), 22)
    put('kidney_dish', [('kit_steel', m)])

    # ---- instrument tray with scissors and a probe
    t, s = MB(), MB()
    bbox(t, -.34, .34, 0, .025, -.24, .24, b=.006)
    for x0, x1, z0, z1 in ((-.34, .34, -.24, -.22), (-.34, .34, .22, .24), (-.34, -.32, -.24, .24), (.32, .34, -.24, .24)):
        bbox(t, x0, x1, .02, .09, z0, z1, b=.005)
    # scissors: two blades crossing plus bow handles
    tube(s, [(-.18, .06, -.06), (.12, .06, .12)], .012, 6)
    tube(s, [(-.18, .06, .12), (.12, .06, -.06)], .012, 6)
    torus(s, (-.24, .06, -.08), 'y', .05, .012, 14, 5)
    torus(s, (-.24, .06, .13), 'y', .05, .012, 14, 5)
    tube(s, [(-.02, .065, -.14), (.28, .065, -.18)], .009, 6)
    tube(s, [(.17, .065, -.14), (.24, .065, -.18)], .018, 6)
    put('instrument_tray', [('kit_steel', t), ('kit_steel', s)])

    # ---- IV bottle on a hook: glass bottle, dark rubber top, label
    g, r, p = MB(), MB(), MB()
    lathe(g, [(.12, 0), (.16, .05), (.16, .42), (.1, .48)], (0, 0, 0), 16)
    cyl_y(r, 0, .48, .54, 0, .06, 12)
    bbox(p, -.1, .1, .12, .3, -.17, -.155, b=.002)
    put('iv_bottle', [('kit_glass', g), ('kit_rubber', r), ('kit_paper', p)])

    # ---- IV bag, soft, with a tube
    m, tube_m = MB(), MB()
    bbox(m, -.18, .18, .04, .5, -.06, .06, b=.03)
    cyl_y(m, 0, 0, .04, 0, .05, 10)
    tube(tube_m, [(0, .05, .02), (.02, .5, .05), (.04, 1.0, .1), (.1, 1.15, .12)], .012, 6)
    put('iv_bag', [('kit_glass', m), ('kit_rubber', tube_m)])

    # ---- slippers by the bed
    m = MB()
    for x in (-.18, .18):
        bbox(m, x - .13, x + .13, 0, .07, -.26, .2, b=.03)
        bbox(m, x - .12, x + .12, .05, .09, -.12, .18, b=.03)
    put('slippers', [('kit_fabric', m)])

    # ---- a standing photo frame
    f, p = MB(), MB()
    bbox(f, -.22, .22, 0, .42, -.02, .02, b=.01)
    bbox(f, -.18, .18, .04, .38, -.025, -.015, b=.004)
    bbox(p, -.28, .28, -.06, 0, -.12, .12, b=.01)
    put('photo_frame', [('kit_wood', f), ('kit_paper', p)])

    # ---- a portable radio, 1950s
    m, d, k = MB(), MB(), MB()
    bbox(m, -.3, .3, 0, .34, -.13, .13, b=.03)
    bbox(d, -.25, .05, .06, .28, -.14, -.128, b=.004)
    for i in range(4):
        bbox(k, .1 + i * .045, .13 + i * .045, .08, .26, -.14, -.132, b=.002)
    torus(d, (.19, .17, -.14), 'z', .045, .01, 16, 5)
    put('radio', [('kit_wood', m), ('kit_dark', d), ('kit_brass', k)])

    # ---- pill bottle
    m, c = MB(), MB()
    lathe(m, [(.07, 0), (.075, .02), (.075, .2)], (0, 0, 0), 14)
    lathe(c, [(.075, .2), (.08, .24)], (0, 0, 0), 14)
    put('pill_bottle', [('kit_white', m), ('kit_red', c)])

    # ---- clipboard with a chart
    m, p, c = MB(), MB(), MB()
    bbox(m, -.22, .22, 0, .32, -.015, .015, b=.008)
    bbox(p, -.19, .19, .02, .3, .016, .02, b=.002)
    for i in range(5):
        bbox(c, -.15, .15, .05 + i * .045, .055 + i * .045, .021, .024, b=.001)
    bbox(c, -.04, .04, .3, .34, -.03, .03, b=.008)
    put('clipboard', [('kit_wood', m), ('kit_paper', p), ('kit_metal', c)])

    # ---- folded towel
    m = MB()
    for i in range(3):
        bbox(m, -.22, .22, i * .045, .045 + i * .045, -.16 + i * .008, .16 - i * .008, b=.02)
    put('towel', [('kit_white', m)])

    # ---- a small potted plant
    pot, leaf, stem = MB(), MB(), MB()
    lathe(pot, [(.16, 0), (.2, .04), (.2, .26), (.23, .3)], (0, 0, 0), 16)
    cyl_y(stem, 0, .28, .62, 0, .018, 8)
    for i in range(9):
        a = i * TAU / 9
        rr = .12 + .13 * (i % 3) / 2
        cx, cz = math.cos(a) * .12, math.sin(a) * .12
        top = .52 + .22 * (i % 4) / 3
        bbox(leaf, cx - .12, cx + .12, top, top + .035, cz - .06, cz + .06, b=.02)
    put('plant_small', [('kit_ceramic', pot), ('kit_green', leaf), ('kit_green', stem)])

    # ---- a vase with dry stems
    v, s, h = MB(), MB(), MB()
    lathe(v, [(.1, 0), (.16, .12), (.13, .34), (.08, .42)], (0, 0, 0), 18)
    for i in range(7):
        a = i * TAU / 7
        tube(s, [(0, .4, 0), (.1 * math.cos(a), .75, .1 * math.sin(a)), (.18 * math.cos(a), 1.0, .18 * math.sin(a))], .008, 5)
        bbox(h, .18 * math.cos(a) - .04, .18 * math.cos(a) + .04, .92, 1.06, .18 * math.sin(a) - .03, .18 * math.sin(a) + .03, b=.012)
    put('vase_flowers', [('kit_ceramic', v), ('kit_wood', s), ('kit_red', h)])

    # ---- a waste bin
    m = MB()
    lathe(m, [(.18, 0), (.2, .03), (.22, .5), (.23, .52)], (0, 0, 0), 18)
    lathe(m, [(.2, .02), (.16, .02)], (0, 0, 0), 18)
    put('bin', [('kit_metal', m)])

    # ---- a coil of cable
    r = MB()
    torus(r, (0, .07, 0), 'y', .24, .035, 28, 6)
    torus(r, (0, .1, 0), 'y', .24, .028, 28, 6)
    tube(r, [(.24, .07, 0), (.36, .03, .12), (.4, .02, .28)], .025, 6)
    put('cable_coil', [('kit_rubber', r)])

    # ---- a bedpan
    m = MB()
    lathe(m, [(.1, 0), (.26, .04), (.3, .15), (.28, .16)], (0, 0, 0), 20)
    put('bedpan', [('kit_steel', m)])

    # ---- a rolled bandage / dressing
    m = MB()
    lathe(m, [(.07, 0), (.12, .07), (.12, .28), (.07, .34)], (0, 0, 0), 16)
    put('bandage', [('kit_fabric', m)])

    # ---- a desk lamp (the ward's warm pool), local +y up
    b, s, sh = MB(), MB(), MB()
    lathe(b, [(.16, 0), (.18, .03), (.18, .07)], (0, 0, 0), 16)
    tube(s, [(0, .06, 0), (.02, .5, 0), (.22, .9, 0), (.42, 1.08, 0)], .022, 6)
    lathe(sh, [(.28, 0), (.18, .12), (.06, .2)], (.42, 1.1, 0), 18)
    put('desk_lamp', [('kit_metal', b), ('kit_metal', s), ('kit_glow', sh)])

    # ---- HERO: translucent head cutaway with the hippocampus glowing
    glass, brain, hip, stand, label = MB(), MB(), MB(), MB(), MB()
    # stand
    lathe(stand, [(.42, 0), (.46, .04), (.46, .12), (.14, .16), (.1, .3)], (0, 0, 0), 24)
    cyl_y(stand, 0, .3, 1.28, 0, .075, 12)
    torus(stand, (0, 1.24, 0), 'y', .26, .025, 24, 6)
    for i in range(3):
        a = i * TAU / 3 + .4
        tube(stand, [(.26 * math.cos(a), 1.24, .26 * math.sin(a)), (.16 * math.cos(a), 1.5, .16 * math.sin(a))], .016, 5)
    # head: a translucent shell, slightly flattened front to back
    sph(glass, (0, 1.88, 0), .58, 22, 14, scale=(.9, 1.0, .94))
    # the face side is closed with a glass jaw/cheek, the crown is the cutaway rim
    tube(glass, [(0, 1.32, -.18), (-.18, 1.42, -.36), (-.28, 1.7, -.42), (-.3, 2.0, -.34), (-.2, 2.3, -.2), (0, 2.38, 0)], .035, 7)
    # brain: two hemispheres and a cerebellum
    sph(brain, (-.13, 1.92, 0), .35, 18, 12, scale=(.78, .9, 1.05))
    sph(brain, (.13, 1.92, 0), .35, 18, 12, scale=(.78, .9, 1.05))
    sph(brain, (0, 1.58, .06), .25, 16, 10, scale=(1.05, .55, .9))
    tube(brain, [(0, 1.62, .02), (0, 1.42, .02), (0, 1.34, .04)], .06, 8)
    # the hippocampus: a seahorse curve on each inner side, glowing
    for sx in (-1, 1):
        pts = [(sx * .09, 1.78, .2), (sx * .15, 1.72, .1), (sx * .18, 1.66, -.04), (sx * .16, 1.6, -.17), (sx * .11, 1.56, -.25), (sx * .05, 1.58, -.29), (sx * .02, 1.63, -.25)]
        tube(hip, pts, .042, 8)
        sph(hip, (sx * .02, 1.63, -.25), .05, 8, 6)
    # a tiny callout label on the stand, readable in set.js
    sign_plane(label, (0, 1.22, .26), (1, 0, 0), (0, 1, 0), .52, .16)
    put('head_cutaway', [('head_glass', glass), ('brain_tissue', brain), ('hippocampus_glow', hip), ('stand_metal', stand), ('sign_head', label)])
    return kit
