# set_hospital.py: the Hartford Hospital operating theatre (or) and the 1953 ward at night (ward).
import math, random
from setkit import MB, bbox, cyl, cyl_y, tube, torus, sph, lathe, quad, sign_plane, lines, TAU
from set_arch import wall, spans, skirting, casing, mullions, window_sill, frame_art, ceiling_grid, floor_grid, floor_plane, ceiling_beams, paneling, grout_wall, grout_floor

OR_MATS = ('floor_tile_or', 'floor_concrete', 'wall_tile_or', 'wainscot_or', 'or_panel_upper', 'ceiling_tile', 'ceiling_grid',
           'trim_wood', 'metal_dark', 'metal_steel', 'surgical_steel', 'surgical_white', 'instrument_steel', 'lamp_surgical',
           'glass_door', 'corridor_wall', 'corridor_floor', 'monitor_case', 'monitor_screen', 'anaesthesia_body',
           'sign_or', 'sign_exit', 'clock_face', 'clock_rim', 'xray_film', 'paper', 'towel', 'iv_bag', 'iv_pole',
           'window_glass', 'distant_window', 'lamp_fitting', 'kit_red', 'curtain_ward', 'wainscot_ward', 'wheel_rubber', 'grout', 'kit_glass')

def Zf(zb): return lambda off: zb + off

def or_table(M, x, z0, z1):
    """A 1953 operating table: pedestal, wheels, top, segmented pad, side rails, head rest, arm board."""
    y = 1.28
    bbox(M['surgical_steel'], x - .42, x + .42, .12, .2, (z0 + z1) / 2 - .42, (z0 + z1) / 2 + .42, b=.03)
    for dx in (-.34, .34):
        for dz in (-.34, .34):
            cyl_y(M['metal_dark'], x + dx, .04, .16, (z0 + z1) / 2 + dz, .075, 10)
    bbox(M['surgical_steel'], x - .14, x + .14, .18, .9, (z0 + z1) / 2 - .16, (z0 + z1) / 2 + .16, b=.03)
    bbox(M['surgical_steel'], x - .58, x + .58, .88, 1.02, (z0 + z1) / 2 - .2, (z0 + z1) / 2 + .2, b=.03)
    bbox(M['surgical_steel'], x - .48, x + .48, y - .12, y, z0, z1, b=.04)
    for i in range(6):
        za = z0 + .06 + i * (z1 - z0 - .2) / 6
        bbox(M['surgical_white'], x - .46, x + .46, y, y + .1, za, za + (z1 - z0 - .2) / 6 - .035, b=.03)
    for sx in (-1, 1):
        tube(M['surgical_steel'], [(x + sx * .5, 1.18, z0 + .1), (x + sx * .55, 1.45, (z0 + z1) / 2), (x + sx * .5, 1.18, z1 - .1)], .022, 8)
        tube(M['surgical_steel'], [(x + sx * .5, 1.3, z0 + .1), (x + sx * .5, 1.3, z1 - .1)], .026, 8)
    # head rest and a padded arm board
    bbox(M['surgical_white'], x - .26, x + .26, y + .1, y + .2, z0 - .2, z0 + .02, b=.05)
    bbox(M['surgical_white'], x - .9, x - .5, y + .02, y + .12, z0 + .4, z0 + 1.0, b=.04)
    # restraint straps
    for z in (z0 + .8, z0 + 1.7, z1 - .7):
        bbox(M['metal_dark'], x - .49, x + .49, y + .1, y + .14, z, z + .05, b=.01)

def surgical_lamp(M, x, y, z, zc):
    """A boom from the ceiling and a big eight-lens surgical lamp over the table."""
    # rail and arms
    bbox(M['metal_steel'], x - 1.4, x + 1.4, zc - .09, zc + .09, z - .12, z + .12, b=.02)
    bbox(M['metal_steel'], x - .25, x + .25, zc - .12, zc + .12, z - .3, z + .3, b=.03)
    tube(M['metal_steel'], [(x, zc, z), (x - .18, zc - .55, z + .3), (x - .5, zc - .95, z + .55)], .06, 8)
    tube(M['metal_steel'], [(x - .5, zc - .95, z + .55), (x - .9, zc - 1.0, z + .25)], .045, 8)
    hubx, huby, hubz = x - .95, zc - 1.02, z + .2
    bbox(M['metal_steel'], hubx - .12, hubx + .12, huby - .14, huby + .14, hubz - .12, hubz + .12, b=.03)
    # the lamp head, slightly tilted toward the table
    lathe(M['surgical_white'], [(.18, 0), (.72, .1), (.86, .22), (.84, .28)], (hubx, huby - .36, hubz), 28)
    torus(M['surgical_steel'], (hubx, huby - .1, hubz), 'y', .84, .03, 32, 6)
    for i in range(8):
        a = i * TAU / 8
        lx, lz = hubx + .58 * math.cos(a), hubz + .58 * math.sin(a)
        lathe(M['lamp_surgical'], [(.1, 0), (.12, .02)], (lx, huby - .34, lz), 16)
        torus(M['surgical_steel'], (lx, huby - .32, lz), 'y', .13, .018, 14, 5)
    # two handles under the rim
    for a in (0, math.pi):
        tube(M['surgical_steel'], [(hubx + .7 * math.cos(a), huby - .28, hubz + .7 * math.sin(a)), (hubx + .9 * math.cos(a), huby - .33, hubz + .9 * math.sin(a))], .025, 8)

def cart(M, x, z, w=.95, d=.62):
    bbox(M['surgical_steel'], x - w / 2, x + w / 2, .72, .78, z - d / 2, z + d / 2, b=.02)
    bbox(M['surgical_steel'], x - w / 2, x + w / 2, .32, .38, z - d / 2, z + d / 2, b=.02)
    for sx in (-1, 1):
        for sz in (-1, 1):
            bbox(M['metal_steel'], x + sx * (w / 2 - .04) - .03, x + sx * (w / 2 - .04) + .03, 0, .74, z + sz * (d / 2 - .04) - .03, z + sz * (d / 2 - .04) + .03, b=.008)
            cyl_y(M['wheel_rubber'] if 'wheel_rubber' in M else 'metal_dark', x + sx * (w / 2 - .04), 0, .09, z + sz * (d / 2 - .04), .06, 10)
    bbox(M['surgical_steel'], x - w / 2 - .03, x - w / 2 + .03, .78, 1.02, z - d / 2, z - d / 2 + .05, b=.01)
    bbox(M['surgical_steel'], x + w / 2 - .03, x + w / 2 + .03, .78, 1.02, z - d / 2, z - d / 2 + .05, b=.01)

def monitor_stand(M, x, z, ry=0):
    bbox(M['metal_steel'], x - .28, x + .28, .06, .1, z - .22, z + .22, b=.02)
    cyl_y(M['metal_steel'], x, .08, 2.3, z, .035, 8)
    # screen housing, tilted toward the table
    bbox(M['monitor_case'], x - .4, x + .4, 2.05, 2.72, z - .18, z + .18, b=.05)
    bbox(M['monitor_screen'], x - .34, x + .34, 2.13, 2.62, z - .19, z - .165, b=.02)
    for i in range(3):
        sph(M['surgical_white'], (x - .2 + i * .2, 2.01, z - .19), .028, 8, 5)
    for s in (-1, 1):
        tube(M['metal_steel'], [(x + s * .36, 2.3, z + .15), (x + s * .5, 2.2, z + .28)], .018, 6)

def wall_clock(M, axis, c, side, u, y):
    n = (0, 0, side) if axis == 'z' else (side, 0, 0)
    # rim, face, hands, a little tick ring
    if axis == 'z':
        bbox(M['clock_rim'], u - .4, u + .4, y - .4, y + .4, min(c, c + side * .06), max(c, c + side * .06), b=.06)
        S = M['clock_face']
        S.poly([(u - .34, y - .34, c + side * .065), (u + .34, y - .34, c + side * .065), (u + .34, y + .34, c + side * .065), (u - .34, y + .34, c + side * .065)], ref=n, uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
        bbox(M['metal_dark'], u - .015, u + .015, y, y + .2, c + side * .07, c + side * .085, b=.005)
        bbox(M['metal_dark'], u, u + .16, y - .015, y + .015, c + side * .07, c + side * .085, b=.005)
    else:
        bbox(M['clock_rim'], min(c, c + side * .06), max(c, c + side * .06), y - .4, y + .4, u - .4, u + .4, b=.06)
        S = M['clock_face']
        S.poly([(c + side * .065, y - .34, u - .34), (c + side * .065, y - .34, u + .34), (c + side * .065, y + .34, u + .34), (c + side * .065, y + .34, u - .34)], ref=n, uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
        bbox(M['metal_dark'], min(c + side * .07, c + side * .085), max(c + side * .07, c + side * .085), y, y + .2, u - .015, u + .015, b=.005)
        bbox(M['metal_dark'], min(c + side * .07, c + side * .085), max(c + side * .07, c + side * .085), y - .015, y + .015, u, u + .16, b=.005)

def corridor(M, x0, x1, z0, z1, H, light_y=3.3, step=2.7, exit_at=None, doors=()):
    """A corridor that keeps going past the door: floor, walls, ceiling, repeated lights, side doors, a far end."""
    floor_grid(M, 'corridor_floor', x0, x1, min(z0, z1), max(z0, z1), .55)
    S = M
    # walls face inward
    wall(S, 'corridor_wall', 'x', x0, min(z0, z1), max(z0, z1), H, 1, [], .55)
    wall(S, 'corridor_wall', 'x', x1, min(z0, z1), max(z0, z1), H, -1, [], .55)
    ceiling_grid(M, 'ceiling_tile', x0, x1, min(z0, z1), max(z0, z1), H, .75)
    # skirting and a green dado line
    skirting(S, 'wainscot_ward' if 'wainscot_ward' in S else 'corridor_wall', 'x', x0, min(z0, z1), max(z0, z1), 1)
    skirting(S, 'wainscot_ward' if 'wainscot_ward' in S else 'corridor_wall', 'x', x1, min(z0, z1), max(z0, z1), -1)
    for z in lines(min(z0, z1) + 1.5, max(z0, z1) - 1, step):
        bbox(M['lamp_surgical'], x0 + .55, x1 - .55, H - .06, H - .01, z - .12, z + .12, b=.02)
        bbox(M['ceiling_grid'], x0 + .35, x1 - .35, H - .1, H - .04, z - .25, z + .25, b=.01)
    # side doors (dark recesses, so the corridor is not a tube)
    for z, sx in doors:
        xx = x0 if sx > 0 else x1
        bbox(M['wainscot_ward'] if 'wainscot_ward' in M else 'corridor_wall', min(xx, xx + sx * .08), max(xx, xx + sx * .08), 0, 2.6, z - .55, z + .55, b=.03)
        bbox(M['glass_door'], min(xx + sx * .09, xx + sx * .11), max(xx + sx * .09, xx + sx * .11), .45, 2.25, z - .4, z + .4, b=.04)
        bbox(M['metal_dark'], min(xx + sx * .11, xx + sx * .14), max(xx + sx * .11, xx + sx * .14), 1.0, 1.08, z - .3, z + .3, b=.01)
    if exit_at is not None:
        z = exit_at
        bbox(M['corridor_wall'], x0, x1, 0, H, min(z, z + .18), max(z, z + .18), b=.03)
        for dx in (-.55, .55):
            bbox(M['glass_door'], (x0 + x1) / 2 + dx - .48, (x0 + x1) / 2 + dx + .48, .2, 3.1, min(z - .02, z), max(z - .02, z), b=.025)
            bbox(M['metal_dark'], (x0 + x1) / 2 + dx - .5, (x0 + x1) / 2 + dx + .5, .2, .32, min(z - .04, z), max(z - .04, z), b=.02)
        sign_plane(M['sign_exit'], ((x0 + x1) / 2, 3.32, z - .03), (1, 0, 0), (0, 1, 0), .9, .28)

def build_or(rng=None):
    rng = rng or random.Random(20261204)
    x0, x1, H, zb = -4.2, 4.2, 4.9, -3.6
    zf, zfloor = 3.3, 22.0
    M = {k: MB() for k in OR_MATS}
    win = (-1.05, 1.05, 0.0, 3.55)       # the glazed double door, and the corridor beyond
    Z = lambda off: zb + off

    floor_grid(M, 'floor_tile_or', x0, x1, zb, zfloor, .6)
    ceiling_grid(M, 'ceiling_tile', x0, x1, zb, zf, H, .62)
    wall(M, 'wall_tile_or', 'z', zb, x0, x1, H, 1, [win])
    wall(M, 'wall_tile_or', 'x', x0, zf, zb, H, 1)
    wall(M, 'wall_tile_or', 'x', x1, zf, zb, H, -1)
    skirting(M, 'wainscot_or', 'z', zb, x0, x1, 1, [win])
    skirting(M, 'wainscot_or', 'x', x0, zf, zb, 1)
    skirting(M, 'wainscot_or', 'x', x1, zf, zb, -1)
    # upper wall panels, proud of the tile, with a dark seam between
    for axis, c, a0, a1, side in (('z', zb, x0, x1, 1), ('x', x0, zf, zb, 1), ('x', x1, zf, zb, -1)):
        ua, ub = (a0, a1) if a0 < a1 else (a1, a0)
        for u in lines(ua + .5, ub - .5, 1.55):
            if axis == 'z' and (win[0] - .2 < u < win[1] + .2): continue
            if axis == 'z':
                bbox(M['or_panel_upper'], u - .7, u + .7, 2.25, 3.85, min(c + side * .005, c + side * .04), max(c + side * .005, c + side * .04), b=.012)
            else:
                bbox(M['or_panel_upper'], min(c + side * .005, c + side * .04), max(c + side * .005, c + side * .04), 2.25, 3.85, u - .7, u + .7, b=.012)
        if axis == 'z':
            bbox(M['metal_steel'], ua, ub, 2.18, 2.24, min(c + side * .002, c + side * .05), max(c + side * .002, c + side * .05), b=.01)
        else:
            bbox(M['metal_steel'], min(c + side * .002, c + side * .05), max(c + side * .002, c + side * .05), 2.18, 2.24, ua, ub, b=.01)

    # ---- the corridor and its glazed doors
    corridor(M, -1.65, 1.65, -3.75, -15.2, 3.6, 3.3, 2.4, -15.0, [(-6.2, 1), (-10.3, -1)])
    casing(M, 'surgical_steel', 'z', zb, 1, win, w=.14, t=.12)
    for dx in (-.5, .5):
        bbox(M['glass_door'], dx - .44, dx + .44, .12, 3.4, zb - .09, zb - .06, b=.03)
        bbox(M['surgical_steel'], dx - .48, dx + .48, .12, .24, zb - .12, zb - .02, b=.015)
        bbox(M['surgical_steel'], dx - .48, dx + .48, 3.3, 3.42, zb - .12, zb - .02, b=.015)
        bbox(M['surgical_steel'], dx - .48, dx - .44, .2, 3.34, zb - .12, zb - .02, b=.012)
        bbox(M['surgical_steel'], dx + .44, dx + .48, .2, 3.34, zb - .12, zb - .02, b=.012)
        bbox(M['metal_dark'], dx - .4, dx + .4, 1.0, 1.08, zb - .16, zb - .09, b=.01)
    sign_plane(M['sign_or'], (0, 4.15, zb + .09), (1, 0, 0), (0, 1, 0), 2.6, .52)
    sign_plane(M['sign_or'], (-2.75, 2.8, zb + .06), (1, 0, 0), (0, 1, 0), 1.25, .32)

    # ---- ceiling: panel seams, vents, the operating light's rail
    for z in lines(zb + .6, zf - .3, 1.25):
        bbox(M['ceiling_grid'], x0, x1, H - .05, H, z - .03, z + .03, b=.008)
    for x in lines(x0 + .7, x1 - .6, 1.25):
        bbox(M['ceiling_grid'], x - .03, x + .03, H - .05, H, zb, zf, b=.008)
    for x, z in ((-2.2, -1.8), (1.9, -1.8), (-2.2, .9), (1.9, .9)):
        bbox(M['lamp_surgical'], x - .7, x + .7, H - .11, H - .03, z - .32, z + .32, b=.03)
        bbox(M['ceiling_grid'], x - .8, x + .8, H - .13, H - .1, z - .42, z + .42, b=.02)
    for x, z in ((-.4, -3.1), (2.6, -3.1)):
        bbox(M['metal_steel'], x - .35, x + .35, H - .12, H - .04, z - .2, z + .2, b=.02)
        for i in range(5):
            bbox(M['metal_dark'], x - .3, x + .3, H - .13, H - .12, z - .16 + i * .08, z - .14 + i * .08, b=.005)

    # ---- the table, the lamp, the carts, the machines
    or_table(M, -1.2, Z(1.0), Z(3.1))
    surgical_lamp(M, -.35, H, Z(1.7), H - .12)
    cart(M, -3.05, Z(2.05), 1.05, .68)
    cart(M, 2.0, Z(2.4), .9, .6)
    monitor_stand(M, 2.85, Z(1.1))
    # anaesthesia machine: tower, screen, knobs, gas cylinders, hoses to the table
    ax, az = 3.55, Z(.95)
    bbox(M['anaesthesia_body'], ax - .5, ax + .5, 0, 2.55, az - .35, az + .35, b=.06)
    bbox(M['monitor_case'], ax - .42, ax + .42, 1.75, 2.42, az - .37, az + .37, b=.04)
    bbox(M['monitor_screen'], ax - .38, ax + .38, 1.82, 2.35, az - .39, az - .36, b=.02)
    for i in range(6):
        sph(M['surgical_white'], (ax - .3 + i * .12, 1.6, az - .37), .026, 8, 5)
    for i in range(3):
        cyl_y(M['metal_steel'], ax - .55 - i * .22, 0, 1.35, az + .1, .13, 12)
        torus(M['metal_dark'], (ax - .55 - i * .22, 1.35, az + .1), 'y', .1, .02, 12, 5)
    tube(M['metal_dark'], [(ax - .45, 2.3, az + .4), (ax - 1.0, 2.1, az + .55), (ax - 1.55, 1.55, Z(2.2))], .035, 6)
    # a pole with two IV bags
    bbox(M['iv_pole'], 1.2, 1.27, 1.9, 1.96, Z(2.6) - .03, Z(2.6) + .03, b=.008)
    cyl_y(M['iv_pole'], 1.24, .05, 4.3, Z(2.6), .025, 8)
    for i in range(4):
        bbox(M['iv_pole'], 1.0, 1.5, 4.18 - i * .02, 4.22 - i * .02, Z(2.6) - .02, Z(2.6) + .02, b=.005)
    for dx in (-.22, .22):
        bbox(M['iv_bag'], 1.24 + dx - .13, 1.24 + dx + .13, 3.35, 4.08, Z(2.6) - .1, Z(2.6) + .1, b=.03)
        tube(M['metal_dark'], [(1.24 + dx, 3.4, Z(2.6) + .1), (1.24 + dx, 2.3, Z(2.6) + .3), (1.2, 1.4, Z(2.5))], .01, 5)

    # ---- scrub sink on the left wall, instrument cabinet on the right
    sx, sz = x0 + .52, Z(4.6)
    bbox(M['surgical_steel'], x0 + .02, sx + .1, 0, .92, sz - 1.2, sz + 1.2, b=.04)
    bbox(M['surgical_white'], x0 + .02, sx + .16, .92, 1.0, sz - 1.25, sz + 1.25, b=.03)
    lathe(M['surgical_steel'], [(.2, 0), (.34, .1), (.3, .22)], (x0 + .3, .98, sz - .35), 18)
    lathe(M['surgical_steel'], [(.2, 0), (.34, .1), (.3, .22)], (x0 + .3, .98, sz + .35), 18)
    for dz in (-.35, .35):
        tube(M['surgical_steel'], [(x0 + .18, 1.02, sz + dz), (x0 + .38, 1.3, sz + dz), (x0 + .3, 1.34, sz + dz)], .018, 6)
    bbox(M['surgical_white'], x0 + .01, x0 + .06, 1.05, 2.55, sz - 1.2, sz + 1.2, b=.02)
    # cabinet: glass front, shelves, trays
    cx0, cx1, cz = 2.55, 4.08, zb + .28
    bbox(M['surgical_steel'], cx0 - .06, cx1 + .06, 0, 3.05, cz - .18, cz + .18, b=.05)
    for y in (.35, 1.1, 1.85, 2.55):
        bbox(M['surgical_steel'], cx0, cx1, y, y + .05, cz - .12, cz + .14, b=.01)
    bbox(M['glass_door'], cx0, cx1, .35, 2.9, cz + .18, cz + .2, b=.02)
    for i in range(3):
        bbox(M['instrument_steel'], cx0 + .18 + i * .48, cx0 + .58 + i * .48, .4, .42, cz - .08, cz + .1, b=.01)
    # X-ray viewer on the right wall
    bbox(M['surgical_white'], x1 - .08, x1 - .02, 2.9, 3.7, Z(3.2) - .6, Z(3.2) + .6, b=.03)
    bbox(M['xray_film'], x1 - .1, x1 - .08, 2.96, 3.64, Z(3.2) - .52, Z(3.2) + .52, b=.02)
    wall_clock(M, 'x', x0, 1, Z(2.1), 3.55)
    sign_plane(M['sign_or'], (x0 + .06, 3.9, Z(1.9)), (0, 0, 1), (0, 1, 0), 1.5, .38)

    # ---- tiled walls and floor: joints as geometry, so the grid survives a small frame
    grout_wall(M, 'grout', 'z', zb, 1, x0, -1.25, .1, H - .15, .62, .62)
    grout_wall(M, 'grout', 'z', zb, 1, 1.25, x1, .1, H - .15, .62, .62)
    grout_wall(M, 'grout', 'x', x0, 1, zb, zf, .1, H - .15, .62, .62)
    grout_wall(M, 'grout', 'x', x1, -1, zb, zf, .1, H - .15, .62, .62)
    grout_floor(M, 'grout', x0, x1, zb, 9.5, .6, .012)

    # ---- wall services: gas outlet panel, suction bottles, a whiteboard of the day's list
    gx, gz = x0 + .06, Z(1.35)
    bbox(M['surgical_white'], gx, gx + .16, 1.55, 2.45, gz - .5, gz + .5, b=.03)
    for zz in (gz - .32, gz, gz + .32):
        cyl(M['metal_steel'], (gx + .16, 2.1, zz), (gx + .24, 2.1, zz), .055, 12)
        torus(M['surgical_steel'], (gx + .19, 2.1, zz), 'x', .07, .012, 12, 5)
        tube(M['metal_dark'], [(gx + .23, 2.1, zz), (gx + .34, 1.85, zz + .06), (gx + .4, 1.5, zz + .1)], .014, 5)
    for i in range(3):
        bbox(M['metal_steel'], gx + .02, gx + .07, 1.2 + i * .1, 1.26 + i * .1, gz + .55, gz + .62, b=.006)
    # suction bottles on a bracket
    for i, zz in enumerate((gz + .72, gz + .9)):
        lathe(M['kit_glass'], [(.12, 0), (.16, .06), (.16, .34), (.1, .4)], (gx + .14, 1.55 + i * .02, zz), 14)
        bbox(M['metal_steel'], gx + .02, gx + .1, 1.5, 1.58, zz - .14, zz + .14, b=.01)
    # whiteboard on the right wall: frame, pale board, pinned sheets and a dark marker line
    wz0, wz1 = Z(1.35) - .75, Z(1.35) + .75
    bbox(M['metal_steel'], x1 - .1, x1 - .04, 2.25, 3.3, wz0, wz1, b=.02)
    bbox(M['surgical_white'], x1 - .12, x1 - .095, 2.3, 3.25, wz0 + .04, wz1 - .04, b=.01)
    for i in range(4):
        bbox(M['paper'], x1 - .125, x1 - .12, 2.42 + (i % 2) * .4, 2.62 + (i % 2) * .4, wz0 + .12 + i * .32, wz0 + .38 + i * .32, b=.004)
    for i in range(7):
        bbox(M['metal_dark'], x1 - .126, x1 - .123, 3.1 - i * .02, 3.11 - i * .02, wz0 + .1, wz0 + .5, b=.002)

    # ---- ceiling conduits and valves, the plant above the theatre
    for xx in (x0 + .75, x1 - .75):
        tube(M['metal_steel'], [(xx, H - .22, zb + .2), (xx, H - .22, zf - .2)], .06, 8)
        for zz in (zb + 1.2, zb + 3.0, zb + 4.8):
            torus(M['metal_dark'], (xx, H - .22, zz), 'z', .09, .02, 12, 5)
            tube(M['metal_dark'], [(xx, H - .22, zz), (xx, H - .45, zz + .12)], .03, 6)
    tube(M['metal_steel'], [(x0 + .75, H - .42, zb + .2), (x1 - .75, H - .42, zb + .2)], .05, 8)
    tube(M['metal_steel'], [(x0 + .75, H - .42, zf - .2), (x1 - .75, H - .42, zf - .2)], .05, 8)

    # ---- a few things left out: kick bucket, stools, a dropped towel, a chart
    bbox(M['metal_steel'], -2.55, -2.05, 0, .45, Z(1.25), Z(1.75), b=.05)
    for dx in (-.22, .22):
        for dz in (-.22, .22):
            cyl_y(M['metal_dark'], -2.3 + dx, 0, .06, Z(1.5) + dz, .05, 8)
    for i, (sx2, sz2) in enumerate(((-3.2, 2.7), (-2.8, 2.9))):
        bbox(M['surgical_white'], sx2 - .22, sx2 + .22, 0, .06, Z(sz2) - .22, Z(sz2) + .22, b=.02)
        cyl_y(M['metal_steel'], sx2, .04, .6, Z(sz2), .03, 8)

    kits = [
        ('instrument_tray', -3.05, 1.0, Z(2.05), .3, 1.0),
        ('kidney_dish', -2.75, 1.0, Z(1.75), -.5, 1.0),
        ('instrument_tray', 2.0, .8, Z(2.4), -.15, .9),
        ('clipboard', 2.05, .8, Z(2.62), .4, 1.0),
        ('towel', 1.65, .8, Z(2.75), -.2, .9),
        ('iv_bottle', 1.28, 0, Z(3.25), .2, .9),
        ('bandage', 2.9, .85, Z(1.55), 0, 1.0),
        ('papers', .7, 0, Z(4.3), .8, 1.0),
        ('bin', -3.55, 0, Z(4.7), .4, 1.0),
        ('head_cutaway', 3.3, 0, Z(3.7), -.5, .92),
        ('glass_water', 2.75, 2.55, Z(.95), .2, .9),
        ('bandage', -.8, 0, Z(4.9), 1.0, .8),
    ]
    walls = [dict(axis='z', c=zb, side=1, a0=x0, a1=x1, openings=[win], mat='wall_tile_or'),
             dict(axis='x', c=x0, side=1, a0=zb, a1=zf, openings=[], mat='wall_tile_or'),
             dict(axis='x', c=x1, side=-1, a0=zb, a1=zf, openings=[], mat='wall_tile_or')]
    hot = [(x0, 0, zb), (x1, 0, zb), (x0, 0, zf), (x1, 0, zf), (-1.2, 0, Z(1.0)), (-1.2, 0, Z(3.1)), (0, 0, zb)]
    return dict(meshes=M, floor=(x0, x1, zb, zfloor), room=(x0, x1, zb, zf), walls=walls, doors=[(0, Z(0), 1.1)],
                kits=kits, hot=hot, win=win)
