# set_ward.py: the 1953 hospital ward at night.
import math, random
from setkit import MB, bbox, cyl, cyl_y, tube, torus, sph, lathe, quad, sign_plane, lines, TAU
from set_arch import wall, spans, skirting, casing, mullions, window_sill, frame_art, ceiling_grid, floor_grid, floor_plane, ceiling_beams, paneling, grout_wall, grout_floor
from set_hospital import corridor, wall_clock

WARD_MATS = ('floor_tile_ward', 'wall_ward', 'wainscot_ward', 'ceiling_tile', 'ceiling_grid', 'trim_wood', 'metal_dark',
             'metal_steel', 'surgical_steel', 'surgical_white', 'bed_frame', 'mattress', 'sheet', 'pillow', 'blanket',
             'curtain_ward', 'iv_pole', 'iv_bag', 'monitor_case', 'monitor_screen', 'desk_lamp_bulb', 'glass_water',
             'glass_door', 'corridor_wall', 'corridor_floor', 'night_glass', 'office_wall', 'office_desk',
             'sign_exit', 'sign_ward', 'clock_face', 'clock_rim', 'paper', 'towel', 'kit_red', 'wheel_rubber',
             'lamp_surgical', 'window_frame', 'distant_window', 'plant_leaf', 'wood_dark', 'wood_furniture', 'grout')
def ward_bed(M, x, z, length=3.1, width=1.55, head=-1):
    """A 1953 hospital bed: frame, wheels, rails, mattress, sheet, pillow, blanket, chart at the foot."""
    hw, hl = width / 2, length / 2
    z0, z1 = z - hl, z + hl
    for sx in (-1, 1):
        for sz in (-1, 1):
            cyl_y(M['bed_frame'], x + sx * (hw - .08), 0, .3, z + sz * (hl - .15), .045, 8)
            cyl(M['wheel_rubber'], (x + sx * (hw - .08), .09, z + sz * (hl - .15) - .05), (x + sx * (hw - .08), .09, z + sz * (hl - .15) + .05), .09, 10)
            bbox(M['bed_frame'], x + sx * (hw - .08) - .04, x + sx * (hw - .08) + .04, .2, .32, z + sz * (hl - .15) - .04, z + sz * (hl - .15) + .04, b=.008)
    bbox(M['bed_frame'], x - hw, x + hw, .3, .52, z0, z1, b=.03)
    bbox(M['bed_frame'], x - hw + .02, x + hw - .02, .48, .58, z0 + .02, z1 - .02, b=.02)
    bbox(M['mattress'], x - hw + .04, x + hw - .04, .56, .92, z0 + .04, z1 - .04, b=.07)
    bbox(M['sheet'], x - hw + .02, x + hw - .02, .9, .97, z0 + .06, z1 - .08, b=.03)
    for i in range(5):
        zz = z0 + .5 + i * .5
        bbox(M['sheet'], x - hw + .03, x + hw - .03, .96, 1.0 + .02 * math.sin(i * 2.1), zz, zz + .28, b=.015)
    hz = z0 + (0.0 if head < 0 else length - .7)
    bbox(M['pillow'], x - .55, x + .55, .92, 1.12, hz + .05, hz + .5, b=.08)
    bbox(M['blanket'], x - hw + .02, x + hw - .02, .94, 1.06, z0 + .55, z1 - .35, b=.03)
    # head and foot boards, tubular
    for zz, h in ((z0, 1.55), (z1, 1.15)):
        bbox(M['bed_frame'], x - hw - .02, x + hw + .02, h, h + .06, zz - .03, zz + .03, b=.012)
        for sx in (-1, 1):
            bbox(M['bed_frame'], x + sx * (hw - .02) - .025, x + sx * (hw - .02) + .025, .4, h, zz - .025, zz + .025, b=.008)
        for sx in (-1, 0, 1):
            bbox(M['bed_frame'], x + sx * (hw - .35) - .02, x + sx * (hw - .35) + .02, .55, h - .05, zz - .015, zz + .015, b=.006)
    # side rails
    for sx in (-1, 1):
        xr = x + sx * (hw + .04)
        tube(M['bed_frame'], [(xr, 1.32, z0 + .3), (xr, 1.32, z1 - .3)], .022, 8)
        tube(M['bed_frame'], [(xr, .95, z0 + .3), (xr, .95, z1 - .3)], .018, 8)
        for zz in lines(z0 + .35, z1 - .35, .18):
            tube(M['bed_frame'], [(xr, .95, zz), (xr, 1.32, zz)], .011, 5)
    # chart clipboard at the foot
    bbox(M['surgical_white'], x - .2, x + .2, 1.15, 1.5, z1 + .02, z1 + .06, b=.02)
    bbox(M['paper'], x - .17, x + .17, 1.2, 1.46, z1 + .06, z1 + .075, b=.01)

def iv_stand(M, x, z, h=4.15):
    cyl_y(M['iv_pole'], x, .05, h, z, .025, 8)
    for i in range(4):
        a = i * TAU / 4
        tube(M['iv_pole'], [(x, .1, z), (x + .32 * math.cos(a), .02, z + .32 * math.sin(a))], .018, 6)
        cyl_y(M['wheel_rubber'], x + .32 * math.cos(a), 0, .06, z + .32 * math.sin(a), .04, 8)
    bbox(M['iv_pole'], x - .35, x + .35, h - .05, h - .01, z - .02, z + .02, b=.008)
    for dx in (-.2, .2):
        bbox(M['iv_bag'], x + dx - .1, x + dx + .1, h - 1.2, h - .08, z - .09, z + .09, b=.03)
        tube(M['metal_dark'], [(x + dx, h - 1.15, z + .1), (x + dx, h - 2.0, z + .25), (x + dx, 1.2, z + .4)], .008, 5)

def curtain_run(M, x, z0, z1, y=4.2, drop=3.5, key='curtain_ward'):
    tube(M['metal_steel'], [(x, y, z0), (x, y, z1)], .02, 6)
    for zz in lines(z0, z1, .35):
        bbox(M[key], x - .03, x + .03, y - drop, y - .05, zz - .04, zz + .04, b=.01)
    for i in range(4):
        zz = z0 + (z1 - z0) * (i + .5) / 4
        tube(M[key], [(x - .05, y - drop + .1, zz), (x + .06, y - drop * .5, zz + .05), (x - .02, y - .08, zz)], .045, 6)

def monitor_wall(M, x, y, z, side=-1):
    bbox(M['monitor_case'], min(x, x + side * .16), max(x, x + side * .16), y - .32, y + .32, z - .5, z + .5, b=.04)
    bbox(M['monitor_screen'], min(x + side * .17, x + side * .19), max(x + side * .17, x + side * .19), y - .26, y + .26, z - .44, z + .44, b=.02)
    for i in range(2):
        tube(M['metal_dark'], [(x + side * .1, y - .3 - i * .12, z + .5), (x + side * .18, y - .5, z + .8), (x + side * .2, y - 1.1, z + .92)], .012, 5)

def build_ward(rng=None):
    rng = rng or random.Random(20261205)
    x0, x1, H, zb = -4.6, 4.6, 4.6, -3.9
    zf, zfloor = 3.3, 22.0
    M = {k: MB() for k in WARD_MATS}
    corr = (-4.42, -1.38, 0.0, 3.5)      # corridor opening in the back wall
    nurse = (1.0, 3.5, 1.25, 3.2)        # glazed nurses' station window
    win = (-.6, 2.4, 1.0, 3.7)          # night window in the left wall (u = z here)
    Z = lambda off: zb + off

    floor_grid(M, 'floor_tile_ward', x0, x1, zb, zfloor, .6)
    grout_floor(M, 'grout', x0, x1, zb, 9.6, .62, .012)
    ceiling_grid(M, 'ceiling_tile', x0, x1, zb, zf, H, .6)
    wall(M, 'wall_ward', 'z', zb, x0, x1, H, 1, [corr, nurse])
    wall(M, 'wall_ward', 'x', x0, zf, zb, H, 1, [win])
    wall(M, 'wall_ward', 'x', x1, zf, zb, H, -1)
    skirting(M, 'wainscot_ward', 'z', zb, x0, x1, 1, [corr])
    skirting(M, 'wainscot_ward', 'x', x0, zf, zb, 1, [win])
    skirting(M, 'wainscot_ward', 'x', x1, zf, zb, -1)
    # green wainscot, a lighter dado, a chair rail
    for axis, c, a0, a1, side, open_ in (('z', zb, x0, x1, 1, [corr, nurse]), ('x', x0, zf, zb, 1, [win]), ('x', x1, zf, zb, -1, [])):
        ua, ub = (a0, a1) if a0 < a1 else (a1, a0)
        for u0, u1 in zip(lines(ua, ub, .7)[:-1], lines(ua, ub, .7)[1:]):
            cu = (u0 + u1) / 2
            if any(o[0] - .02 <= cu <= o[1] + .02 and o[2] < 1.25 for o in open_): continue
            if axis == 'z':
                bbox(M['wainscot_ward'], u0, u1, 0, 1.22, min(c + side * .004, c + side * .025), max(c + side * .004, c + side * .025), b=.004)
            else:
                bbox(M['wainscot_ward'], min(c + side * .004, c + side * .025), max(c + side * .004, c + side * .025), 0, 1.22, u0, u1, b=.004)
        if axis == 'z':
            bbox(M['metal_steel'], ua, ub, 1.2, 1.26, min(c + side * .002, c + side * .04), max(c + side * .002, c + side * .04), b=.008)
        else:
            bbox(M['metal_steel'], min(c + side * .002, c + side * .04), max(c + side * .002, c + side * .04), 1.2, 1.26, ua, ub, b=.008)

    # ---- corridor past the beds, and the nurses' station beyond the glass
    corridor(M, -4.42, -1.38, -3.95, -16.6, 3.55, 3.25, 2.5, -16.35, [(-7.0, 1), (-11.4, 1)])
    # corridor beds and IV stands: real depth past the opening
    ward_bed(M, -2.5, -6.9, 3.0, 1.45)
    ward_bed(M, -2.5, -10.4, 3.0, 1.45)
    iv_stand(M, -1.85, -6.9 - 1.25)
    iv_stand(M, -1.85, -10.4 - 1.25)
    ward_bed(M, -2.5, -13.7, 3.0, 1.45)
    # far exit glow and a wheelchair by the wall
    sign_plane(M['sign_exit'], (-2.9, 3.42, -16.3), (1, 0, 0), (0, 1, 0), .8, .26)
    wcx, wcz = -1.6, -13.0
    for sx in (-1, 1):
        torus(M['wheel_rubber'], (wcx + sx * .42, .48, wcz), 'x', .42, .045, 24, 6)
        tube(M['surgical_steel'], [(wcx + sx * .42, .9, wcz), (wcx + sx * .42, .95, wcz + .35)], .02, 6)
    bbox(M['curtain_ward'], wcx - .42, wcx + .42, .55, .66, wcz - .3, wcz + .28, b=.04)
    bbox(M['curtain_ward'], wcx - .42, wcx + .42, .66, 1.35, wcz - .34, wcz - .27, b=.03)
    tube(M['surgical_steel'], [(wcx, .7, wcz - .3), (wcx, .45, wcz + .2)], .018, 5)

    # nurses' station: an opening with glass, a counter, a warm room behind
    casing(M, 'trim_wood', 'z', zb, 1, nurse, w=.1, t=.1)
    for i in range(3):
        u = nurse[0] + (nurse[1] - nurse[0]) * (i + 1) / 3
        bbox(M['window_frame'], u - .03, u + .03, nurse[2], nurse[3], zb + .01, zb + .05, b=.008)
    bbox(M['glass_door'], nurse[0], nurse[1], nurse[2], nurse[3], zb + .02, zb + .045, b=.02)
    bbox(M['trim_wood'], nurse[0] - .15, nurse[1] + .15, 1.05, 1.18, zb + .05, zb + .55, b=.03)
    # the office behind: floor, walls, a desk, shelves, a lamp, a chair
    ox0, ox1, oz0, oz1, oH = .9, 3.65, -6.6, -4.0, 3.4
    floor_grid(M, 'office_wall', ox0, ox1, oz0, oz1, .8)
    wall(M, 'office_wall', 'z', oz0, ox0, ox1, oH, 1)
    wall(M, 'office_wall', 'x', ox1, oz0, oz1, oH, -1)
    wall(M, 'office_wall', 'x', ox0, oz0, oz1, oH, 1)
    ceiling_grid(M, 'ceiling_tile', ox0, ox1, oz0, -4.0, oH, .7)
    bbox(M['office_desk'], 1.35, 3.2, .72, .8, -5.35, -4.7, b=.03)
    for sx in (1.45, 3.1):
        bbox(M['office_desk'], sx - .04, sx + .04, 0, .74, -5.3, -4.75, b=.01)
    bbox(M['wood_dark'], 2.55, 2.75, .8, 1.4, -5.15, -4.95, b=.02)
    bbox(M['wood_dark'], 2.55, 2.75, .8, 1.4, -5.15, -4.95, b=.02)
    for i in range(4):
        bbox(M['office_desk'], 1.0, 3.4, 1.7 + i * .45, 1.74 + i * .45, -6.0, -5.7, b=.02)
        for j in range(4):
            bbox(M['paper'], 1.1 + j * .5, 1.45 + j * .5, 1.74 + i * .45, 1.78 + i * .45, -5.92, -5.75, b=.006)
    # a desk lamp and a chair
    bbox(M['metal_dark'], 1.75, 1.9, .8, .86, -5.2, -5.0, b=.01)
    tube(M['metal_dark'], [(1.82, .85, -5.1), (1.82, 1.3, -5.0), (2.0, 1.45, -4.9)], .018, 6)
    lathe(M['desk_lamp_bulb'], [(.2, 0), (.12, .12), (.04, .18)], (2.0, 1.42, -4.9), 14)
    bbox(M['wood_dark'], 2.5, 3.0, .45, .55, -4.55, -4.1, b=.03)
    bbox(M['wood_dark'], 2.5, 3.0, .55, 1.4, -4.2, -4.1, b=.03)
    for sx in (2.55, 2.95):
        bbox(M['wood_dark'], sx - .03, sx + .03, 0, .48, -4.5, -4.2, b=.01)

    sign_plane(M['sign_ward'], (2.25, 3.47, zb + .05), (1, 0, 0), (0, 1, 0), 1.5, .34)
    sign_plane(M['sign_exit'], (-2.9, 3.86, zb + .06), (1, 0, 0), (0, 1, 0), .9, .27)

    # ---- night window on the left wall and the far street beyond it
    casing(M, 'trim_wood', 'x', x0, 1, win, w=.1, t=.1)
    mullions(M, 'window_frame', 'x', x0, 1, win, nx=2, ny=2, f=.05, glass_key='night_glass')
    window_sill(M, 'window_frame', 'x', x0, 1, win)
    for z in lines(win[0] + .2, win[1] - .1, .7):
        bbox(M['distant_window'], x0 - .55, x0 - .1, .7, 2.7, z, z + .35, b=.02)
    bbox(M['office_wall'], x0 - 1.4, x0 - .9, 0, 5.5, win[0] - 2, win[1] + 2, b=.06)

    # ---- ceiling: tiles, a grid, five long fixtures, two curtain tracks
    for z in lines(zb + .4, zf - .4, 1.1):
        bbox(M['ceiling_grid'], x0, x1, H - .05, H, z - .025, z + .025, b=.006)
    for x in lines(x0 + .6, x1 - .5, 1.1):
        bbox(M['ceiling_grid'], x - .025, x + .025, H - .05, H, zb, zf, b=.006)
    for z in (-2.9, -1.2, .5, 2.2):
        bbox(M['lamp_surgical'], -1.6, 1.6, H - .09, H - .02, z - .16, z + .16, b=.02)
        bbox(M['metal_steel'], -1.75, 1.75, H - .11, H - .08, z - .24, z + .24, b=.015)
    curtain_run(M, 1.35, -3.25, .15, 4.18, 3.6)
    curtain_run(M, 1.35, .45, 3.15, 4.18, 3.6)
    curtain_run(M, 3.95, -3.2, -1.0, 4.15, 2.2)

    # ---- the wall grid: panel seams above the wainscot, a grab rail, gas outlets over each bed
    paneling(M, 'wainscot_ward', 'z', zb, 1, x0 + .15, x1 - .15, 1.34, 3.92, .98, .045, .022)
    paneling(M, 'wainscot_ward', 'x', x0, 1, zb + .15, zf - .15, 1.34, 3.92, 1.02, .045, .022)
    paneling(M, 'wainscot_ward', 'x', x1, -1, zb + .15, zf - .15, 1.34, 3.92, 1.02, .045, .022)
    tube(M['metal_steel'], [(x0 + .2, 1.38, zb + .14), (x1 - .2, 1.38, zb + .14)], .028, 8)
    for x in lines(x0 + .35, x1 - .35, .55):
        tube(M['metal_steel'], [(x, 1.38, zb + .14), (x, 1.34, zb + .03)], .014, 5)
    tube(M['metal_steel'], [(x1 - .14, 1.38, zb + .2), (x1 - .14, 1.38, zf - .2)], .028, 8)
    for zz, x in ((-1.75, 1.7), (1.55, 1.7)):
        bbox(M['surgical_white'], x - .28, x + .28, 2.3, 2.85, zb + .03, zb + .09, b=.02)
        for dz in (-.12, .12):
            cyl(M['metal_steel'], (x + dz, 2.55, zb + .09), (x + dz, 2.55, zb + .18), .045, 10)
            torus(M['metal_dark'], (x + dz, 2.55, zb + .15), 'z', .055, .012, 10, 5)
            tube(M['metal_dark'], [(x + dz, 2.52, zb + .17), (x + dz + .05, 2.35, zb + .26), (x + dz + .02, 1.55, zb + .3)], .01, 5)
        bbox(M['metal_steel'], x - .2, x + .2, 3.05, 3.12, zb + .03, zb + .08, b=.01)
    # a chart board and two framed notices between the beds
    bbox(M['surgical_white'], -.2, .55, 2.05, 2.95, zb + .03, zb + .08, b=.02)
    for i in range(5):
        bbox(M['paper'], -.14, .48, 2.2 + i * .14, 2.3 + i * .14, zb + .085, zb + .095, b=.003)
    for x, w, h in ((-1.35, .5, .66), (3.9, .46, .6)):
        frame_art(M, 'trim_wood', 'paper', 'z', zb, 1, x, 2.7, w, h)

    # ---- radiator below the night window, its pipes running to the wall
    for zz in lines(win[0] + .1, win[1] - .1, .1):
        bbox(M['metal_steel'], x0 + .12, x0 + .28, .16, .66, zz - .02, zz + .02, b=.004)
    bbox(M['metal_steel'], x0 + .11, x0 + .29, .1, .18, win[0] + .05, win[1] - .05, b=.012)
    bbox(M['metal_steel'], x0 + .11, x0 + .29, .64, .72, win[0] + .05, win[1] - .05, b=.012)

    # ---- a closed door on the right wall, with a chart holder and a glove box
    dz0, dz1 = .75, 1.92
    casing(M, 'trim_wood', 'x', x1, -1, (dz0, dz1, 0, 2.55), w=.1, t=.08)
    bbox(M['wood_furniture'], x1 - .09, x1 - .02, .02, 2.48, dz0 + .05, dz1 - .05, b=.02)
    for zz in (dz0 + .16, dz0 + .62):
        bbox(M['wood_dark'], x1 - .1, x1 - .09, .2, 1.1, zz, zz + .44, b=.01)
        bbox(M['wood_dark'], x1 - .1, x1 - .09, 1.22, 2.36, zz, zz + .44, b=.01)
    sph(M['metal_steel'], (x1 - .12, 1.02, dz0 + .9), .04, 10, 6)
    bbox(M['metal_steel'], x1 - .1, x1 - .04, 1.38, 1.66, Z(3.0) - .18, Z(3.0) + .18, b=.01)
    bbox(M['paper'], x1 - .11, x1 - .1, 1.42, 1.62, Z(3.0) - .12, Z(3.0) + .12, b=.003)
    bbox(M['surgical_white'], x1 - .1, x1 - .04, 1.72, 1.96, Z(3.0) - .22, Z(3.0) + .22, b=.012)

    # ---- ceiling conduits and a couple of wall vents: the plant above the beds
    for xx in (-3.85, 3.85):
        tube(M['metal_steel'], [(xx, H - .2, zb + .2), (xx, H - .2, zf - .2)], .05, 8)
        for zz in (zb + .8, zb + 2.4, zb + 3.8):
            torus(M['metal_dark'], (xx, H - .2, zz), 'z', .075, .018, 10, 5)
    for x in (-3.0, .2, 3.1):
        bbox(M['metal_steel'], x - .32, x + .32, H - .16, H - .1, zb + .5, zb + .62, b=.012)
        for i in range(4):
            bbox(M['metal_dark'], x - .27, x + .27, H - .17, H - .16, zb + .52 + i * .022, zb + .535 + i * .022, b=.002)

    # ---- beds, nightstands, IV stands, the rolling table and its lamp
    ward_bed(M, 2.7, -1.75)
    ward_bed(M, 2.7, 1.55)
    iv_stand(M, 1.9, -3.1)
    iv_stand(M, 1.9, .2)
    # nightstand between the beds
    bbox(M['wood_furniture'], 2.2, 3.2, 0, .82, -.08, .42, b=.03)
    bbox(M['wood_dark'], 2.22, 3.18, .48, .64, .41, .44, b=.008)
    bbox(M['wood_dark'], 2.22, 3.18, .12, .28, .41, .44, b=.008)
    for y in (.2, .56):
        sph(M['metal_dark'], (2.7, y, .45), .03, 8, 5)
    # rolling table with the ward's warm desk lamp
    bbox(M['surgical_steel'], .65, 1.75, .82, .88, 1.35, 2.15, b=.02)
    bbox(M['surgical_steel'], .75, 1.65, .35, .4, 1.45, 2.05, b=.02)
    for x in (.75, 1.65):
        for z in (1.45, 2.05):
            cyl_y(M['metal_steel'], x, .05, .84, z, .025, 8)
            cyl_y(M['wheel_rubber'], x, 0, .09, z, .06, 8)
    bbox(M['metal_steel'], .6, .66, .88, 1.25, 1.75, 1.8, b=.01)
    tube(M['metal_steel'], [(.63, 1.2, 1.77), (.8, 1.55, 1.7), (1.0, 1.6, 1.65)], .018, 6)
    lathe(M['desk_lamp_bulb'], [(.26, 0), (.16, .14), (.05, .22)], (1.0, 1.56, 1.65), 18)
    lathe(M['metal_steel'], [(.28, 0), (.18, .15), (.06, .24)], (1.0, 1.58, 1.65), 18)
    # wall monitor, its glow on the paint
    monitor_wall(M, x1 - .05, 2.55, Z(1.6), -1)
    wall_clock(M, 'x', x1, -1, Z(4.2), 3.4)

    # ---- what people left on the nightstands: carafe, cup, chart, a plant by the window
    bbox(M['glass_water'], 2.3, 2.6, .82, 1.25, .05, .33, b=.06)
    bbox(M['paper'], 2.3, 2.95, .82, .85, -.02, .25, b=.01)

    kits = [
        ('carafe', 2.55, .82, .1, .2, .9),
        ('mug', 3.0, .82, .15, .5, .9),
        ('papers', 2.3, 0, .7, .6, 1.0),
        ('clipboard', 1.3, 0, -.15, -.3, 1.0),
        ('towel', 1.2, 0, 1.0, .2, .9),
        ('bedpan', 3.4, 0, -1.0, .1, .9),
        ('bin', 4.1, 0, -.8, .4, 1.0),
        ('plant_small', -4.1, 0, -.08, .2, 1.0),
        ('head_cutaway', 3.95, 0, -1.55, -.55, .9),
        ('vase_flowers', 2.4, .82, -.02, 0, .8),
        ('glass_water', 1.05, .88, 1.7, .1, .9),
        ('pill_bottle', 2.2, .82, .3, -.3, .9),
        ('slippers', 1.45, 0, -.9, -.6, .9),
        ('papers', 1.5, 0, -.6, .2, .8),
        ('bandage', 1.1, .88, 1.5, .2, .8),
    ]
    walls = [dict(axis='z', c=zb, side=1, a0=x0, a1=x1, openings=[corr, nurse], mat='wall_ward'),
             dict(axis='x', c=x0, side=1, a0=zb, a1=zf, openings=[win], mat='wall_ward'),
             dict(axis='x', c=x1, side=-1, a0=zb, a1=zf, openings=[], mat='wall_ward')]
    hot = [(x0, 0, zb), (x1, 0, zb), (x0, 0, zf), (x1, 0, zf), (1.0, 0, Z(1.0)), (2.7, 0, Z(1.55)), (-2.9, 0, zb), (3.9, 0, Z(1.6))]
    return dict(meshes=M, floor=(x0, x1, zb, zfloor), room=(x0, x1, zb, zf), walls=walls, doors=[(-2.9, Z(0), 1.5)],
                kits=kits, hot=hot, win=win)
