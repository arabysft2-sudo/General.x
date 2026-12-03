# set_bedroom.py: the 1953 bedroom (home) and the same room in 2008 (home2). Built on three.js axes, 1 unit = 1 D.
import math, random
from setkit import MB, bbox, cyl, cyl_y, tube, torus, sph, lathe, quad, sign_plane, lines, TAU
from set_arch import wall, spans, skirting, casing, mullions, window_sill, frame_art, ceiling_grid, floor_grid, floor_plane, lamp_ceiling, ceiling_beams, paneling, grout_wall, grout_floor

MATS = ('floor_wood', 'floor_rug', 'wall_bedroom', 'wall_home2', 'trim_wood', 'ceiling_plaster', 'ceiling_stain', 'peel',
        'window_frame', 'window_glass', 'curtain', 'bedding', 'mattress', 'sheet', 'pillow', 'blanket', 'wood_furniture', 'wood_dark', 'kit_red',
        'metal_dark', 'metal_steel', 'lamp_warm', 'lamp_fitting', 'picture_a', 'picture_b', 'picture_c', 'plant_leaf', 'pot_ceramic',
        'street_asphalt', 'street_sidewalk', 'brick_facade', 'roof_tar', 'distant_window', 'street_lamp', 'street_lamp_glow',
        'car_paint', 'car_glass', 'sign_street', 'tree_bark', 'tree_leaf', 'paper', 'glass_water')

def build_bedroom(name, d, faded=False, rng=None):
    """d = -1: the back wall (and the street) is at -z, the camera at +z (home).
       d = +1: the same room seen from the street side, back wall at +z (home2)."""
    rng = rng or random.Random(20261203)
    x0, x1, H, zb = -3.75, 3.75, 4.7, d * 3.15
    zf = zb - d * 6.9                     # the open, camera-side line of the room
    zfloor = zb - d * 22.0                # the floor runs on under the camera
    Z = lambda off: zb - d * off          # off = distance into the room from the back wall
    Zb = lambda off: zb + d * off         # off = distance out into the street
    M = {k: MB() for k in MATS}
    wallkey = 'wall_home2' if faded else 'wall_bedroom'
    trim = 'trim_wood'
    win = (-3.15, -0.55, 1.4, 3.7)        # window opening in the back wall

    # ---- shell: floor, back wall, side walls, ceiling, skirting, crown
    floor_plane(M, 'floor_wood', x0, x1, zfloor, zb, 0)
    # board joints as real edges, so the floor still reads at the frame's bottom
    for z in lines(min(zfloor, zb), max(zfloor, zb), .34):
        bbox(M['wood_dark'], x0, x1, .003, .0065, z - .007, z + .007, b=.001)
    for x in lines(x0, x1, 2.6):
        bbox(M['wood_dark'], x -.008, x + .008, .003, .0075, min(zfloor, zb), max(zfloor, zb), b=.001)
    ceiling_grid(M, 'ceiling_plaster', x0, x1, zb, zf, H, .62)
    back_open = [win]
    wall(M, wallkey, 'z', zb, x0, x1, H, -d, back_open)
    wall(M, wallkey, 'x', x0, zf, zb, H, 1)
    wall(M, wallkey, 'x', x1, zf, zb, H, -1)
    # the open front edge: a short return on each side, so the room is not a paper box
    for xs, s in ((x0, 1), (x1, -1)):
        bbox(M[trim], min(xs, xs + s * .2), max(xs, xs + s * .2), 0, H, min(zf, zf + d * .18), max(zf, zf + d * .18), b=.02)
    skirting(M, trim, 'z', zb, x0, x1, -d, back_open)
    skirting(M, trim, 'x', x0, zf, zb, 1)
    skirting(M, trim, 'x', x1, zf, zb, -1)
    for axis, c, a0, a1, side in (('z', zb, x0, x1, -d), ('x', x0, zf, zb, 1), ('x', x1, zf, zb, -1)):
        if axis == 'z':
            bbox(M[trim], a0, a1, H - .16, H - .06, min(c, c - side * .05), max(c, c - side * .05), b=.01)
        else:
            bbox(M[trim], min(c, c - side * .05), max(c, c - side * .05), H - .16, H - .06, a0, a1, b=.01)
    # a picture rail 2.5 D up, a line that reads in every shot
    for axis, c, a0, a1, side in (('z', zb, x0, x1, -d), ('x', x0, zf, zb, 1), ('x', x1, zf, zb, -1)):
        if axis == 'z':
            bbox(M[trim], a0, a1, 2.56, 2.6, min(c, c - side * .04), max(c, c - side * .04), b=.006)
        else:
            bbox(M[trim], min(c, c - side * .04), max(c, c - side * .04), 2.56, 2.6, a0, a1, b=.006)

    # ---- the large window and its street
    casing(M, trim, 'z', zb, -d, win, w=.11, t=.09)
    mullions(M, 'window_frame', 'z', zb, -d, win, nx=3, ny=2, f=.05, glass_key='window_glass')
    window_sill(M, 'window_frame', 'z', zb, -d, win)
    # curtain rod, rings, two heavy panels with folds, tied back
    rod_y, rod_z = 4.05, zb - d * .24
    bbox(M['metal_dark'], win[0] - .38, win[1] + .38, rod_y - .025, rod_y + .025, min(rod_z, rod_z - d * .04), max(rod_z, rod_z - d * .04), b=.01)
    for x in lines(win[0] - .35, win[1] + .35, .3):
        torus(M['metal_dark'], (x, rod_y, rod_z), 'z', .055, .012, 12, 5)
    for xa, xb in ((win[0] - .3, win[0] + .28), (win[1] - .27, win[1] + .31)):
        # a panel: a slab with three folded ridges
        zc = zb - d * .2
        bbox(M['curtain'], xa, xb, .45, rod_y - .02, min(zc, zc - d * .07), max(zc, zc - d * .07), b=.03)
        for i in range(3):
            x = xa + (xb - xa) * (i + .5) / 3
            tube(M['curtain'], [(x, .6, zc - d * .08), (x + .02, 2.0, zc - d * .11), (x - .01, 3.4, zc - d * .08)], .035, 6)
        bbox(M['curtain'], xa - .01, xb + .01, .44, .5, min(zc - d * .1, zc), max(zc - d * .1, zc), b=.02)

    # street: a lit far layer, never a flat plate behind the glass
    street_ground(M, Zb, d, faded)
    street_far(M, Zb, d, faded, rng)
    # the street door sign you can read through / beside the window in the wide
    sign_plane(M['sign_street'], (1.9, 3.55, Zb(19.0) - d * .02), (1, 0, 0), (0, 1, 0), 2.2, .5)

    # ---- the bed: frame, legs, headboard, mattress, sheets, pillow, folded blanket
    bx, bh = -2.62, .9
    b0, b1 = .05, 3.45                    # off along the bed
    def bedbox(key, xa, xb, ya, yb, o0, o1, b=.02):
        bbox(M[key], xa, xb, ya, yb, min(Z(o0), Z(o1)), max(Z(o0), Z(o1)), b=b)
    for xa, xb in ((bx - bh + .05, bx - bh + .16), (bx + bh - .16, bx + bh - .05)):
        for o in (b0 + .1, b1 - .42):
            bedbox('wood_dark', xa, xb, 0, .42, o, o + .13, .012)
    bedbox('wood_furniture', bx - bh, bx + bh, .32, .56, b0, b1, .025)
    bedbox('wood_furniture', bx - bh - .04, bx + bh + .04, .46, .6, b0, b1, .02)
    # headboard with a top rail and two panels
    bedbox('wood_furniture', bx - bh - .06, bx + bh + .06, 0, 1.95, b0 - d * .0, b0 + .13, .03)
    bedbox('wood_dark', bx - bh + .05, bx - .06, .5, 1.7, b0 + .13, b0 + .16, .01)
    bedbox('wood_dark', bx + .06, bx + bh - .05, .5, 1.7, b0 + .13, b0 + .16, .01)
    bedbox('metal_dark', bx - bh - .1, bx + bh + .1, 1.92, 2.0, b0, b0 + .2, .02)
    # mattress + sheet + pillow
    bedbox('mattress', bx - bh + .04, bx + bh - .04, .56, .96, b0 + .2, b1 - .15, .05)
    bedbox('sheet', bx - bh + .02, bx + bh - .02, .93, 1.0, b0 + .35, b1 - .2, .02)
    for i in range(7):                     # rumpled folds, not a flat slab
        o = b0 + .5 + i * .36
        bedbox('sheet', bx - bh + .03, bx + bh - .03, .98 + .02 * math.sin(i * 1.7), 1.03 + .025 * math.sin(i * 2.1), o, o + .22, .012)
    bedbox('pillow', bx - .72, bx + .72, .96, 1.2, b0 + .25, b0 + .72, .09)
    bedbox('pillow', bx - .6, bx + .62, 1.17, 1.33, b0 + .28, b0 + .66, .08)
    bedbox('blanket', bx - bh + .01, bx + bh - .01, .95, 1.1, b1 - 1.05, b1 - .3, .03)
    # a throw sliding off the foot
    M['blanket'].poly([(bx - bh, .62, Z(b1 - .2)), (bx + bh, .62, Z(b1 - .2)), (bx + bh - .1, .02, Z(b1 + .28)), (bx - bh + .15, .02, Z(b1 + .3))], ref=(0, 1, 0), uv=[(0, 0), (2, 0), (2, 1.5), (0, 1.5)])

    # ---- nightstand with a drawer, a lower shelf, and a lamp base
    nx = -1.5
    nz0, nz1 = .5, 1.15
    bedbox('wood_furniture', nx - .36, nx + .36, 0, .9, nz0, nz1, .03)
    bedbox('wood_dark', nx - .33, nx + .33, .58, .76, nz0 - .01, nz0 + .015, .008)
    bedbox('wood_dark', nx - .33, nx + .33, .18, .36, nz0 - .01, nz0 + .015, .008)
    for y in (.27, .67):
        sph(M['metal_dark'], (nx, y, Z(nz0) - d * .03), .035, 10, 6)
    bedbox('wood_furniture', nx - .3, nx + .3, .02, .06, nz0 + .05, nz1 - .05, .015)
    # a 1950s bedside lamp: turned base + cloth shade
    lathe(M['pot_ceramic'], [(.14, 0), (.18, .04), (.1, .16), (.06, .3)], (nx + .02, .9, Z(.82)), 18)
    lathe(M['curtain'], [(.28, 0), (.2, .16), (.1, .26)], (nx + .02, 1.18, Z(.82)), 20)
    sph(M['lamp_warm'], (nx + .02, 1.24, Z(.82)), .06, 10, 6)

    # ---- chair by the window, a cushion, four turned legs
    cx, cz = 2.15, 1.1
    bbox(M['wood_dark'], cx - .48, cx + .48, .46, .56, min(Z(cz - .45), Z(cz + .45)), max(Z(cz - .45), Z(cz + .45)), b=.03)
    bbox(M['blanket'] if faded else M['curtain'], cx - .43, cx + .43, .56, .64, min(Z(cz - .4), Z(cz + .4)), max(Z(cz - .4), Z(cz + .4)), b=.04)
    for xa in (cx - .46, cx + .46):
        for o in (cz - .43, cz + .43):
            cyl_y(M['wood_dark'], xa, 0, .48, Z(o), .035, 8)
    bbox(M['wood_furniture'], cx - .48, cx + .48, .56, 1.5, min(Z(cz + .35), Z(cz + .45)), max(Z(cz + .35), Z(cz + .45)), b=.03)
    for xa in (cx - .38, cx + .38):
        bbox(M['wood_dark'], xa - .03, xa + .03, .7, 1.46, min(Z(cz + .36), Z(cz + .42)), max(Z(cz + .36), Z(cz + .42)), b=.01)
    bbox(M['wood_furniture'], cx - .5, cx + .5, 1.45, 1.55, min(Z(cz + .34), Z(cz + .46)), max(Z(cz + .34), Z(cz + .46)), b=.02)

    # ---- dresser on the right wall, with drawers, knobs, a mirror and a runner
    dxa, dxb = 2.95, 3.58
    dz0, dz1 = 2.65, 4.55
    bbox(M['wood_furniture'], dxa, dxb, 0, 1.32, min(Z(dz0), Z(dz1)), max(Z(dz0), Z(dz1)), b=.04)
    bbox(M['wood_dark'], dxa - .01, dxb + .01, 1.28, 1.34, min(Z(dz0 - .05), Z(dz1 + .05)), max(Z(dz0 - .05), Z(dz1 + .05)), b=.02)
    for i in range(3):
        o0 = dz0 + .15 + i * .58
        bbox(M['wood_dark'], dxa - .012, dxa + .01, .16 + i * .36, .44 + i * .36, min(Z(o0), Z(o0 + .48)), max(Z(o0), Z(o0 + .48)), b=.008)
        sph(M['metal_dark'], (dxa - .03, .3 + i * .36, Z(o0 + .24)), .035, 10, 6)
    bbox(M['curtain'], dxa - .01, dxb + .01, 1.32, 1.35, min(Z(dz0 + .3), Z(dz1 - .3)), max(Z(dz0 + .3), Z(dz1 - .3)), b=.01)
    # mirror: frame + glass, on the wall above
    frame_art(M, 'trim_wood', 'window_glass', 'x', x1, -1, Z(3.55), 2.35, .95, 1.2)

    # ---- wardrobe at the front right: two doors, cornice, knobs
    wx0, wx1, wo0, wo1 = 2.62, 3.6, 5.15, 6.55
    bbox(M['wood_furniture'], wx0, wx1, 0, 3.7, min(Z(wo0), Z(wo1)), max(Z(wo0), Z(wo1)), b=.05)
    bbox(M['wood_dark'], wx0 - .05, wx1 + .05, 3.68, 3.82, min(Z(wo0 - .05), Z(wo1 + .05)), max(Z(wo0 - .05), Z(wo1 + .05)), b=.03)
    for o0 in (wo0 + .06, wo0 + .72):
        bbox(M['wood_dark'], wx0 - .02, wx0 - .003, .12, 3.55, min(Z(o0), Z(o0 + .62)), max(Z(o0), Z(o0 + .62)), b=.012)
        sph(M['metal_dark'], (wx0 - .055, 1.9, Z(o0 + .58)), .035, 10, 6)

    # ---- rug with a border and fringe
    rx0, rx1, ro0, ro1 = -1.2, 2.35, 2.25, 4.9
    floor_plane(M, 'floor_rug', rx0, rx1, Z(ro1), Z(ro0), .012)
    for x in lines(rx0 + .08, rx1 - .08, .18):
        for o in (ro0 + .05, ro1 - .05):
            bbox(M['trim_wood'], x - .015, x + .015, .012, .03, Z(o) - .03, Z(o) + .03, b=.005)
    # picture frames: right wall, left wall, and one small above the bed
    frame_art(M, 'trim_wood', 'picture_a', 'x', x1, -1, Z(1.1), 3.15, .7, .55)
    frame_art(M, 'trim_wood', 'picture_b', 'x', x1, -1, Z(4.75), 2.95, .55, .72)
    frame_art(M, 'trim_wood', 'picture_c', 'x', x0, 1, Z(5.35), 3.1, .8, .6)
    frame_art(M, 'trim_wood', 'picture_b', 'z', zb, -d, 1.65, 3.95, .62, .42)

    # ---- raised paneling: wainscot and upper panels, a real grid of edges on every wall the camera passes
    paneling(M, 'trim_wood', 'z', zb, -d, win[1] + .28, x1 - .1, .22, 1.06, .72)
    paneling(M, 'trim_wood', 'z', zb, -d, win[1] + .28, x1 - .1, 1.06, 2.47, .9)
    paneling(M, 'trim_wood', 'x', x1, -1, zb + .2, zf - .18, .22, 1.06, .74)
    paneling(M, 'trim_wood', 'x', x1, -1, zb + .2, zf - .18, 1.06, 2.47, .92)
    paneling(M, 'trim_wood', 'x', x0, 1, zb + .2, zf - .18, .22, 1.06, .78)
    paneling(M, 'trim_wood', 'x', x0, 1, zb + .2, zf - .18, 1.06, 2.47, .96)

    # ---- radiator under the window: cast-iron fins and pipes, the cold side of the room
    rx0, rx1 = win[0] + .12, win[1] - .12
    rz = zb + d * .16
    bbox(M['metal_steel'], rx0, rx1, .12, .2, min(rz, rz + d * .18), max(rz, rz + d * .18), b=.015)
    bbox(M['metal_steel'], rx0, rx1, .64, .72, min(rz, rz + d * .18), max(rz, rz + d * .18), b=.015)
    for x in lines(rx0 + .06, rx1 - .06, .095):
        bbox(M['metal_steel'], x - .022, x + .022, .18, .66, min(rz + d * .02, rz + d * .16), max(rz + d * .02, rz + d * .16), b=.006)
    for x, yy in ((rx0 - .08, .66), (rx1 + .08, .2)):
        tube(M['metal_dark'], [(x, yy, rz + d * .09), (x, .06, rz + d * .09)], .022, 6)

    # ---- a shelf on the right wall, a sconce, a calendar: the small density the close shots live on
    shz0, shz1 = -2.72, -1.12
    for sy in (2.02, 2.66):
        bbox(M['wood_furniture'], x1 - .3, x1 - .02, sy, sy + .05, shz0, shz1, b=.012)
        for zz in (shz0 + .1, shz1 - .1):
            bbox(M['wood_dark'], x1 - .28, x1 - .05, sy - .2, sy, zz - .025, zz + .025, b=.006)
    # books and a box on the lower shelf
    for i, (zz, w, h) in enumerate(((shz0 + .18, .09, .3), (shz0 + .29, .08, .26), (shz0 + .38, .1, .32), (shz1 - .55, .18, .22), (shz1 - .34, .16, .19))):
        bbox(M['wood_dark'] if i % 2 else M['curtain'], x1 - .25, x1 - .05, 2.07, 2.07 + h, zz, zz + w, b=.008)
    bbox(M['pot_ceramic'], x1 - .24, x1 - .06, 2.71, 2.87, shz1 - .35, shz1 - .17, b=.02)
    frame_art(M, 'trim_wood', 'paper', 'x', x1, -1, Z(.15), 2.1, .44, .58)
    # wall sconce with a little shade
    bbox(M['metal_dark'], x1 - .06, x1 - .01, 2.72, 2.78, Z(.72) - .03, Z(.72) + .03, b=.006)
    tube(M['metal_dark'], [(x1 - .04, 2.75, Z(.72)), (x1 - .2, 2.9, Z(.72)), (x1 - .25, 2.98, Z(.72))], .018, 6)
    lathe(M['curtain'], [(.16, 0), (.1, .12), (.04, .18)], (x1 - .25, 2.95, Z(.72)), 14)
    sph(M['lamp_warm'], (x1 - .25, 2.92, Z(.72)), .045, 8, 6)

    # ---- a closed door on the left wall, with casing and panels
    dz0, dz1 = 1.15, 2.3
    casing(M, 'trim_wood', 'x', x0, 1, (dz0, dz1, 0, 2.55), w=.1, t=.08)
    bbox(M['wood_furniture'], x0 + .02, x0 + .09, .02, 2.48, dz0 + .05, dz1 - .05, b=.02)
    for zz in (dz0 + .18, dz0 + .68):
        bbox(M['wood_dark'], x0 + .09, x0 + .1, .2, 1.08, zz, zz + .5, b=.01)
        bbox(M['wood_dark'], x0 + .09, x0 + .1, 1.2, 2.38, zz, zz + .5, b=.01)
    sph(M['metal_dark'], (x0 + .12, 1.02, dz0 + .95), .04, 10, 6)

    # ---- coat hooks and two heavy coats beside the window
    bbox(M['metal_dark'], .05, 1.42, 2.28, 2.32, zb + d * .05, zb + d * .09, b=.006)
    for x in (.25, .66, 1.08, 1.34):
        tube(M['metal_dark'], [(x, 2.28, zb + d * .07), (x, 2.18, zb + d * .16)], .018, 6)
    for x, w in ((.3, .4), (1.12, .32)):
        M['curtain'].poly([(x - w / 2, 2.2, Z(.18)), (x + w / 2, 2.2, Z(.18)), (x + w / 2 + .08, .95, Z(.32)), (x - w / 2 + .06, .9, Z(.3))], ref=(0, 0, -d), uv=[(0, 0), (1, 0), (1, 1), (0, 1)])

    # ---- ceiling lamp and a small ceiling rose
    lamp_ceiling(M, 'lamp_fitting', 'lamp_warm', -.35, Z(2.45), H, drop=.72)
    lathe(M['lamp_fitting'], [(.24, 0), (.18, .05), (.1, .08)], (-.35, H, Z(2.45)), 18)

    # ---- home2: the same room, faded: peel, a ceiling stain, a dust sheet, a bare bulb
    if faded:
        # a dark damp stain on the ceiling (an irregular flat patch)
        cs = []
        cx0, cz0 = .4, Z(2.1)
        for i in range(18):
            a = i * TAU / 18
            rr = .38 + .18 * math.sin(i * 2.3) + .12 * math.cos(i * 1.7)
            cs.append((cx0 + rr * math.cos(a), H - .008, cz0 + rr * 1.3 * math.sin(a)))
        M['ceiling_stain'].poly(cs, ref=(0, -1, 0), uv=[(p[0], p[2]) for p in cs])
        # the room has stood empty: water damage, then wallpaper that let go. A dark halo behind every tear.
        def wallq(axis, u, y, w, h, lift):
            if axis == 'z':
                zz = zb - d * lift
                return ([(u, y, zz), (u + w, y, zz), (u + w, y + h, zz), (u, y + h, zz)], (0, 0, -d))
            xx = (x0 if u < 0 else x1) + (1 if u < 0 else -1) * lift
            return ([(xx, y, u), (xx, y, u + w), (xx, y + h, u + w), (xx, y + h, u)], ((1 if u < 0 else -1), 0, 0))
        for i in range(22):
            axis = rng.choice(('z', 'z', 'x'))
            u = rng.uniform(-3.3, 3.1) if axis == 'z' else rng.uniform(zb - 5.8, zb - .4)
            y = rng.uniform(.35, 3.9) if axis == 'z' else rng.uniform(.35, 3.9)
            w = rng.uniform(.18, .72); h = rng.uniform(.28, 1.15)
            q, n = wallq(axis, u, y, w, h, .004)
            M['ceiling_stain'].poly(q, ref=n, uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
            q, n = wallq(axis, u + .02, y + .02, w - .04, h - .04, .009)
            M['peel'].poly(q, ref=n, uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
        # one big tear over the bed, with the lath showing through
        q, n = wallq('z', -2.95, .95, 1.75, 1.5, .003)
        M['ceiling_stain'].poly(q, ref=n, uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
        for u in lines(-2.9, -1.25, .085):
            bbox(M['wood_dark'], u - .012, u + .012, .98, 2.4, zb - d * .006, zb - d * .016, b=.002)
        for y in lines(1.05, 2.35, .11):
            bbox(M['wood_dark'], -2.9, -1.25, y - .008, y + .008, zb - d * .006, zb - d * .015, b=.002)
        # damp streaks running down from the window
        for x in lines(-3.05, -.7, .22):
            bbox(M['ceiling_stain'], x - .03, x + .03, .9, 2.5, zb - d * .002, zb - d * .005, b=.002)
        # a dust sheet over the bed, folds and all
        for i in range(11):
            o = .15 + i * .31
            bbox(M['sheet'], bx - bh - .04, bx + bh + .04, 1.0 + .03 * math.sin(i * 1.9), 1.09 + .04 * math.sin(i * 2.7), Z(o), Z(o + .34), b=.025)
        for i in range(5):
            tube(M['sheet'], [(bx - bh - .02, 1.08, Z(.2 + i * .63)), (bx + .1 * math.sin(i), 1.3, Z(.55 + i * .63)), (bx + bh + .02, 1.05, Z(.85 + i * .63))], .05, 6)
        # the dresser under a sheet, a collapsed table, boxes, papers and a fallen frame in the foreground
        bbox(M['sheet'], 2.88, 3.66, 1.3, 1.42, Z(4.62), Z(2.6), b=.04)
        for i in range(3):
            tube(M['sheet'], [(2.9, 1.4, Z(4.4 - i * .5)), (3.25, 1.5, Z(4.2 - i * .5)), (3.62, 1.36, Z(4.0 - i * .5))], .04, 6)
        for i, (xx, zz, w, h) in enumerate(((1.65, 4.9, .8, .45), (1.85, 4.65, .7, .38), (1.4, 4.55, .55, .5))):
            bbox(M['wood_furniture'], xx - w / 2, xx + w / 2, 0, h, Z(zz) - w / 2, Z(zz) + w / 2, b=.02)
            bbox(M['wood_dark'], xx - w / 2, xx - w / 2 + .05, h, h + .3, Z(zz) - w / 2, Z(zz) + w / 2, b=.01)
            bbox(M['wood_dark'], xx + w / 2 - .05, xx + w / 2, h, h + .22, Z(zz) - w / 2, Z(zz) + w / 2, b=.01)
        for i in range(9):
            xx = .2 + rng.uniform(-1.4, 2.3); zz = Z(3.2 + rng.uniform(0, 2.4)); a = rng.uniform(0, TAU)
            M['paper'].poly([(xx - .22, .018, zz - .3), (xx + .22, .018, zz - .28), (xx + .23, .018, zz + .3), (xx - .2, .018, zz + .28)], ref=(0, 1, 0), uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
        bbox(M['wood_dark'], .75, 1.55, .02, .07, Z(4.1) - .46, Z(4.1) + .46, b=.012)
        M['picture_b'].poly([(.8, .075, Z(4.1) - .4), (1.5, .075, Z(4.1) - .4), (1.5, .075, Z(4.1) + .4), (.8, .075, Z(4.1) + .4)], ref=(0, 1, 0), uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
        # a couple of loose wallpaper curls off the corner, and one bare bulb
        for zz in (Z(2.2), Z(3.6)):
            M['peel'].poly([(3.72, 2.2, zz), (3.72, 2.2, zz + .32), (3.5, 1.7, zz + .26), (3.55, 1.75, zz - .02)], ref=(-1, 0, 0), uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
        cyl_y(M['metal_dark'], -.35, H - .9, H, Z(2.45), .012, 5)
        sph(M['lamp_warm'], (-.35, H - .95, Z(2.45)), .1, 10, 6)

    # ---- what the scatter needs: low clutter, wall faces, hot spots
    kits = [
        ('book_stack', -1.66, .9, Z(.66), .5, 1.0),
        ('glass_water', -1.36, .9, Z(.98), .1, 1.0),
        ('pill_bottle', -1.72, .9, Z(.94), -.4, .9),
        ('slippers', -1.35, 0, Z(2.0), -.5, 1.0),
        ('papers', -2.05, 0, Z(4.1), .7, 1.0),
        ('bin', 3.42, 0, Z(4.75), .2, 1.0),
        ('cable_coil', -3.3, 0, Z(5.1), .0, .9),
        ('plant_small', -3.22, 0, Z(4.7), 1.2, 1.0),
        ('photo_frame', 3.15, 1.34, Z(3.15), -1.3, 1.0),
        ('mug', 3.24, 1.34, Z(3.85), .4, .9),
        ('radio', 3.25, 1.34, Z(2.85), .1, .85),
        ('vase_flowers', 3.22, 1.34, Z(4.2), 0, .8),
        ('head_cutaway', 2.72, 0, Z(2.15), -.35, .92),
        ('towel', 2.55, 0, Z(5.6), .25, .9),
    ]
    walls = [
        dict(axis='z', c=zb, side=-d, a0=x0, a1=x1, openings=[win], mat=wallkey),
        dict(axis='x', c=x0, side=1, a0=zf, a1=zb, openings=[], mat=wallkey),
        dict(axis='x', c=x1, side=-1, a0=zf, a1=zb, openings=[], mat=wallkey),
    ]
    hot = [(x0, 0, zb), (x1, 0, zb), (x0, 0, zf), (x1, 0, zf), (win[0] - .2, 0, zb), (win[1] + .2, 0, zb), (-.35, 0, Z(2.45))]
    return dict(meshes=M, floor=(x0, x1, min(zfloor, zb), max(zfloor, zb)), room=(x0, x1, min(zf, zb), max(zf, zb)),
                walls=walls, doors=[], kits=kits, hot=hot, win=win)


def street_ground(M, Zb, d, faded):
    # a sidewalk at the window, a road, a far kerb, all running past the house
    for xa, xb in ((-14, 14),):
        bbox(M['street_sidewalk'], xa, xb, -.03, .02, min(Zb(.25), Zb(3.1)), max(Zb(.25), Zb(3.1)), b=.02)
        bbox(M['street_asphalt'], xa, xb, -.05, -.01, min(Zb(3.1), Zb(15.5)), max(Zb(3.1), Zb(15.5)), b=.02)
        bbox(M['street_sidewalk'], xa, xb, -.03, .02, min(Zb(15.5), Zb(19.0)), max(Zb(15.5), Zb(19.0)), b=.02)
    # kerbs
    for o in (3.06, 15.5):
        bbox(M['street_sidewalk'], -14, 14, -.02, .14, min(Zb(o), Zb(o + .12)), max(Zb(o), Zb(o + .12)), b=.015)
    # road markings
    for x in lines(-12, 12, 1.6):
        bbox(M['street_sidewalk'], x, x + .9, -.012, -.004, min(Zb(8.8), Zb(9.05)), max(Zb(8.8), Zb(9.05)), b=.004)
    # a street lamp: post, arm, glowing head
    lx, lz = -2.1, Zb(4.6)
    cyl_y(M['street_lamp'], lx, 0, 4.6, lz, .055, 8)
    bbox(M['street_lamp'], lx - .55, lx + .02, 4.45, 4.55, lz - .05, lz + .05, b=.01)
    torus(M['street_lamp'], (lx - .52, 4.35, lz), 'x', .12, .025, 12, 5)
    sph(M['street_lamp_glow'], (lx - .52, 4.2, lz), .14, 12, 8)
    # a parked car, a 1950s sedan silhouette
    car_x, car_z = 2.3, Zb(6.4)
    bbox(M['car_paint'], car_x - 1.5, car_x + 1.5, .3, .95, car_z - .7, car_z + .7, b=.12)
    bbox(M['car_paint'], car_x - .85, car_x + .85, .9, 1.55, car_z - .55, car_z + .55, b=.12)
    bbox(M['car_glass'], car_x - .8, car_x + .8, 1.12, 1.5, car_z - .57, car_z + .57, b=.08)
    for wx in (car_x - 1.0, car_x + 1.0):
        for wz in (car_z - .72, car_z + .72):
            cyl(M['metal_dark'], (wx, .35, wz - .12), (wx, .35, wz + .12), .3, 14)
    # a bare winter tree further along
    tx, tz = 6.0, Zb(5.3)
    cyl_y(M['tree_bark'], tx, 0, 3.4, tz, .12, 8)
    for i in range(5):
        a = i * TAU / 5
        tube(M['tree_bark'], [(tx, 3.0, tz), (tx + .8 * math.cos(a), 4.2, tz + .8 * math.sin(a)), (tx + 1.4 * math.cos(a), 4.9, tz + 1.4 * math.sin(a))], .04, 5)
        sph(M['tree_leaf'], (tx + 1.5 * math.cos(a), 4.9, tz + 1.5 * math.sin(a)), .55, 10, 7, scale=(1, .8, 1))
    if faded:
        # the street in 2008: a flatter, colder set of shadows; a bin and a hydrant
        bbox(M['metal_dark'], -4.8, -4.4, 0, 1.0, min(Zb(3.6), Zb(4.0)), max(Zb(3.6), Zb(4.0)), b=.05)
        cyl_y(M['kit_red'] if 'kit_red' in M else 'metal_dark', 4.4, 0, .75, Zb(3.4), .13, 10)


def street_far(M, Zb, d, faded, rng):
    """The far side of the street: three brick fronts, windows, roofs, a shop sign. Seen only through the window, so
       it is built across the whole window cone and tall enough for every camera."""
    zf = Zb(19.5)
    # the building opposite: three joined fronts with different heights and window grids
    for i, (xa, xb, h, tone) in enumerate(((-13, -6.0, 10.5, 0), (-6.0, -0.5, 12.5, 0), (-.5, 6.5, 9.2, 0), (6.5, 13, 11.4, 0))):
        bbox(M['brick_facade'], xa, xb, 0, h, min(zf, zf + d * 1.4), max(zf, zf + d * 1.4), b=.06)
        bbox(M['roof_tar'], xa - .15, xb + .15, h, h + .35, min(zf - .15, zf + d * 1.55), max(zf - .15, zf + d * 1.55), b=.05)
        # windows: a grid of lit and dark panes, each slightly proud of the brick
        for cx in lines(xa + .7, xb - .7, 1.5):
            for y in lines(1.7, h - 1.4, 2.3):
                lit = rng.random() < (.42 if not faded else .28)
                key = 'distant_window' if lit else 'car_glass'
                bbox(M[key], cx - .38, cx + .38, y - .55, y + .55, min(zf - d * .06, zf), max(zf - d * .06, zf), b=.03)
                if lit:
                    bbox(M['window_frame'], cx - .44, cx + .44, y - .6, y + .6, min(zf - d * .02, zf - d * .01), max(zf - d * .02, zf - d * .01), b=.02)
        # a ground-floor shop front, with a warm sign
        bbox(M['wood_dark'], xa + .5, xb - .5, 0, 2.5, min(zf - d * .12, zf), max(zf - d * .12, zf), b=.04)
        bbox(M['distant_window'], xa + .8, xb - .8, .5, 2.1, min(zf - d * .15, zf - d * .13), max(zf - d * .15, zf - d * .13), b=.02)
        bbox(M['sign_street'], xa + .7, xb - .7, 2.55, 3.0, min(zf - d * .18, zf - d * .15), max(zf - d * .18, zf - d * .15), b=.02)
    # a distant lamp across the road, a hydrant, a bench: dark silhouettes that break the flat
    for lx in (-6.8, .8, 7.2):
        cyl_y(M['street_lamp'], lx, 0, 3.8, Zb(16.4), .05, 8)
        sph(M['street_lamp_glow'], (lx, 3.7, Zb(16.4)), .11, 10, 6)
