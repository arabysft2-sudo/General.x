# set_arch.py: walls with real openings, skirting, casings, windows and doors, shared by the four places.
import math
from setkit import MB, bbox, cyl, cyl_y, tube, torus, sph, lathe, quad, sign_plane, lines, TAU

def wall_pt(axis, c, u, y):
    return (u, y, c) if axis == 'z' else (c, y, u)

def wall_n(axis, side):
    return (0, 0, side) if axis == 'z' else (side, 0, 0)

def wall(S, key, axis, c, a0, a1, H, side, openings=(), step=.45, y0=0, y1=None):
    """A wall face at c, u from a0..a1, with rectangular openings (u0,u1,y0,y1) cut out.
       axis 'z': u runs x, normal +-z; axis 'x': u runs z, normal +-x. UV = (u, height)."""
    y1 = H if y1 is None else y1
    if a1 < a0: a0, a1 = a1, a0
    m = S[key]
    for ua, ub in zip(lines(a0, a1, step)[:-1], lines(a0, a1, step)[1:]):
        for ya, yb in zip(lines(y0, y1, step)[:-1], lines(y0, y1, step)[1:]):
            cu, cy = (ua + ub) / 2, (ya + yb) / 2
            cut = any(o[0] - .012 <= cu <= o[1] + .012 and o[2] - .012 <= cy <= o[3] + .012 for o in openings)
            if cut: continue
            m.poly([wall_pt(axis, c, ua, ya), wall_pt(axis, c, ub, ya), wall_pt(axis, c, ub, yb), wall_pt(axis, c, ua, yb)],
                   ref=wall_n(axis, side), uv=[(ua, ya), (ub, ya), (ub, yb), (ua, yb)])
    # reveals: jambs, header and (for a window) sill go through the wall, away from the room side
    t = .2
    for o in openings:
        ua, ub, ya, yb = o
        for uu, s in ((ua, -1), (ub, 1)):
            a = wall_pt(axis, c, uu, ya); b = wall_pt(axis, c, uu, yb)
            d = wall_pt(axis, c - side * t, uu, ya); e = wall_pt(axis, c - side * t, uu, yb)
            ref = (s, 0, 0) if axis == 'z' else (0, 0, s)
            m.poly([a, b, e, d], ref=ref, uv=[(0, 0), (0, yb - ya), (t, yb - ya), (t, 0)])
        a = wall_pt(axis, c, ua, yb); b = wall_pt(axis, c, ub, yb)
        d = wall_pt(axis, c - side * t, ua, yb); e = wall_pt(axis, c - side * t, ub, yb)
        m.poly([a, b, e, d], ref=(0, -1, 0), uv=[(ua, 0), (ub, 0), (ub, t), (ua, t)])
        if ya > .02:
            a = wall_pt(axis, c, ua, ya); b = wall_pt(axis, c, ub, ya)
            d = wall_pt(axis, c - side * t, ua, ya); e = wall_pt(axis, c - side * t, ub, ya)
            m.poly([a, b, e, d], ref=(0, 1, 0), uv=[(ua, 0), (ub, 0), (ub, t), (ua, t)])

def spans(a0, a1, cuts):
    out, u = [], a0
    for c0, c1 in sorted(cuts):
        if c0 > u + .01: out.append((u, c0))
        u = max(u, c1)
    if u < a1 - .01: out.append((u, a1))
    return out

def skirting(S, key, axis, c, a0, a1, side, openings=(), h=.18, t=.045):
    if a1 < a0: a0, a1 = a1, a0
    cuts = [(o[0], o[1]) for o in openings if o[2] < .05]
    for ua, ub in spans(a0, a1, cuts):
        n = 1 if axis == 'z' else 0
        # a thin proud board on the room side of the wall
        if axis == 'z':
            x0, x1, z0, z1 = ua, ub, c - side * .005, c + side * t
        else:
            x0, x1, z0, z1 = c - side * .005, c + side * t, ua, ub
        bbox(S[key], x0, x1, 0, h, z0, z1, b=.008, skip=((1, -1),))
        bbox(S[key], min(x0, x1) - .012, max(x0, x1) + .012, h, h + .035, min(z0, z1) - .012, max(z0, z1) + .012, b=.006, skip=((1, -1),))

def casing(S, key, axis, c, side, o, w=.09, t=.06):
    ua, ub, ya, yb = o
    def put(u0, u1, y0, y1):
        if axis == 'z':
            x0, x1, z0, z1 = u0, u1, c - side * .004, c + side * t
        else:
            x0, x1, z0, z1 = c - side * .004, c + side * t, u0, u1
        bbox(S[key], x0, x1, y0, y1, z0, z1, b=.008)
    put(ua - w, ua, ya, yb + w)
    put(ub, ub + w, ya, yb + w)
    put(ua - w, ub + w, yb, yb + w)

def mullions(S, key, axis, c, side, o, nx=2, ny=1, f=.045, glass_key=None):
    """A window's frame: outer casing, then a grid of glazing bars; glass sits just behind the face."""
    ua, ub, ya, yb = o
    if glass_key:
        S[glass_key].poly([wall_pt(axis, c - side * .07, ua + .02, ya + .02), wall_pt(axis, c - side * .07, ub - .02, ya + .02),
                           wall_pt(axis, c - side * .07, ub - .02, yb - .02), wall_pt(axis, c - side * .07, ua + .02, yb - .02)],
                          ref=wall_n(axis, side), uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
    for i in range(1, nx):
        u = ua + (ub - ua) * i / nx
        if axis == 'z':
            bbox(S[key], u - f / 2, u + f / 2, ya, yb, c - side * .01, c + side * .035, b=.006)
        else:
            bbox(S[key], c - side * .01, c + side * .035, ya, yb, u - f / 2, u + f / 2, b=.006)
    for j in range(1, ny):
        y = ya + (yb - ya) * j / ny
        if axis == 'z':
            bbox(S[key], ua, ub, y - f / 2, y + f / 2, c - side * .01, c + side * .035, b=.006)
        else:
            bbox(S[key], c - side * .01, c + side * .035, y - f / 2, y + f / 2, ua, ub, b=.006)

def window_sill(S, key, axis, c, side, o, t=.18):
    ua, ub, ya, yb = o
    if axis == 'z':
        bbox(S[key], ua - .1, ub + .1, ya - .06, ya + .01, c - side * .16, c + side * .12, b=.01)
    else:
        bbox(S[key], c - side * .16, c + side * .12, ya - .06, ya + .01, ua - .1, ub + .1, b=.01)

def frame_art(S, key_frame, key_art, axis, c, side, u, y, w, h, tilt=0.0):
    """A framed picture hung on a wall. The art plane is 1 UV square for the canvas picture."""
    n = wall_n(axis, side)
    if axis == 'z':
        zf = c + side * .035
        bbox(S[key_frame], u - w / 2 - .07, u + w / 2 + .07, y - h / 2 - .07, y + h / 2 + .07, min(zf, zf + side * .045), max(zf, zf + side * .045), b=.008)
        S[key_art].poly([(u - w / 2, y - h / 2, zf + side * .05), (u + w / 2, y - h / 2, zf + side * .05), (u + w / 2, y + h / 2, zf + side * .05), (u - w / 2, y + h / 2, zf + side * .05)],
                        ref=n, uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
    else:
        xf = c + side * .035
        bbox(S[key_frame], min(xf, xf + side * .045), max(xf, xf + side * .045), y - h / 2 - .07, y + h / 2 + .07, u - w / 2 - .07, u + w / 2 + .07, b=.008)
        S[key_art].poly([(xf + side * .05, y - h / 2, u - w / 2), (xf + side * .05, y - h / 2, u + w / 2), (xf + side * .05, y + h / 2, u + w / 2), (xf + side * .05, y + h / 2, u - w / 2)],
                        ref=n, uv=[(0, 0), (1, 0), (1, 1), (0, 1)])

def ceiling_grid(S, key, x0, x1, z0, z1, H, step=.8):
    S[key].grid(lambda x, z: (x, H, z), lines(x0, x1, step), lines(z0, z1, step), (0, -1, 0))

def floor_grid(S, key, x0, x1, z0, z1, step=.8, y=0):
    S[key].grid(lambda x, z: (x, y, z), lines(x0, x1, step), lines(z0, z1, step), (0, 1, 0))

def floor_plane(S, key, x0, x1, z0, z1, y=.004):
    S[key].poly([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], ref=(0, 1, 0),
                uv=[(x0, z0), (x1, z0), (x1, z1), (x0, z1)])

def lamp_ceiling(S, key_fit, key_lamp, x, z, H, drop=.62):
    """A cord, a bevelled shade, a warm bulb: the room's visible practical."""
    cyl_y(S[key_fit], x, H - drop, H, z, .018, 6)
    lathe(S[key_fit], [(.1, 0), (.42, .1), (.55, .26)], (x, H - drop - .3, z), 24)
    lathe(S[key_fit], [(.02, 0), (.02, .06)], (x, H - drop - .36, z), 10)
    sph(S[key_lamp], (x, H - drop - .34, z), .12, 12, 8)
    # a ring on the shade and three little hooks
    torus(S[key_fit], (x, H - drop - .2, z), 'y', .5, .014, 24, 5)
    for i in range(3):
        a = i * TAU / 3
        tube(S[key_fit], [(x + .48 * math.cos(a), H - drop - .18, z + .48 * math.sin(a)), (x + .32 * math.cos(a), H - drop - .05, z + .32 * math.sin(a))], .01, 4)

def ceiling_beams(S, key, x0, x1, z0, z1, H, n=3):
    for z in lines(z0, z1, (z1 - z0) / n):
        bbox(S[key], x0, x1, H - .14, H, z - .08, z + .08, b=.02)

def paneling(S, key, axis, c, side, a0, a1, y0, y1, step=.8, w=.055, t=.022):
    """Raised stiles and rails on a wall: a grid of real edges the camera can read at any distance."""
    if a1 < a0: a0, a1 = a1, a0
    def put(u0, u1, v0, v1):
        if axis == 'z':
            bbox(S[key], u0, u1, v0, v1, min(c, c + side * t), max(c, c + side * t), b=.004)
        else:
            bbox(S[key], min(c, c + side * t), max(c, c + side * t), v0, v1, u0, u1, b=.004)
    for u in lines(a0 + w / 2, a1 - w / 2, step):
        put(u - w / 2, u + w / 2, y0, y1)
    for y in (y0 + w / 2, y1 - w / 2):
        put(a0, a1, y - w / 2, y + w / 2)

def grout_wall(S, key, axis, c, side, a0, a1, y0, y1, step_u=.6, step_y=.6, t=.012, proud=.006):
    """Tile joints as thin proud strips: the tile pattern survives minification when it is geometry."""
    if a1 < a0: a0, a1 = a1, a0
    for u in lines(a0, a1, step_u)[1:-1]:
        if axis == 'z':
            bbox(S[key], u - t / 2, u + t / 2, y0, y1, min(c, c + side * proud), max(c, c + side * proud), b=.002)
        else:
            bbox(S[key], min(c, c + side * proud), max(c, c + side * proud), y0, y1, u - t / 2, u + t / 2, b=.002)
    for y in lines(y0, y1, step_y)[1:-1]:
        if axis == 'z':
            bbox(S[key], a0, a1, y - t / 2, y + t / 2, min(c, c + side * proud), max(c, c + side * proud), b=.002)
        else:
            bbox(S[key], min(c, c + side * proud), max(c, c + side * proud), y - t / 2, y + t / 2, a0, a1, b=.002)

def grout_floor(S, key, x0, x1, z0, z1, step=.6, t=.014, y=.006):
    if x1 < x0: x0, x1 = x1, x0
    if z1 < z0: z0, z1 = z1, z0
    for x in lines(x0, x1, step)[1:-1]:
        bbox(S[key], x - t / 2, x + t / 2, y, y + .004, z0, z1, b=.002)
    for z in lines(z0, z1, step)[1:-1]:
        bbox(S[key], x0, x1, y, y + .004, z - t / 2, z + t / 2, b=.002)
