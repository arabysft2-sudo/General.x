// scenes/set.js: Henry Molaison's four places (pass 3, environment).
// Geometry: blender/build_set.py -> assets/set/{kit,home,or,ward,home2}.glb + scatter.json (instanced props + decals).
// Textures: assets/tex/*.jpg (procedural, seamless), decals.png from the same recipes. Light is data: one PLACES entry per place.
// Coordinates: every place is built around its own origin in three.js axes (1 unit = 1 D); groups sit at the film's offsets.
import { readGlb } from '../../../cartoon/world/look/glb.js';
import { createLightRig } from '../../../cartoon/world/look/lights.js';
import { createKit } from '../../../cartoon/world/look/rigkit.js';

const ART = new URL('../assets/', import.meta.url);
const hex = h => { const n = parseInt(h.replace('#', ''), 16); return [(n >> 16 & 255) / 255, (n >> 8 & 255) / 255, (n & 255) / 255]; };
const norm = v => { const l = Math.hypot(...v) || 1; return v.map(x => x / l); };
const AT = { home: [0, 0], or: [400, 0], ward: [400, -400], home2: [-400, 0] };

// ---------- the four places, their sizes and where their light comes from (positions include the zone offset)
const ROOM = {
  home:  { at: AT.home,  back: -3.15, front: 3.75, w: 7.5, h: 4.7, sky: [.30, .25, .20], ground: [.10, .08, .06], fog: ['#2a2119', .010] },
  or:    { at: AT.or,    back: -3.60, front: 3.30, w: 8.4, h: 4.9, sky: [.28, .32, .34], ground: [.09, .10, .11], fog: ['#1c272b', .012] },
  ward:  { at: AT.ward,  back: -3.90, front: 3.30, w: 9.2, h: 4.6, sky: [.07, .10, .12], ground: [.025, .035, .04], fog: ['#071317', .020] },
  home2: { at: AT.home2, back: 3.15, front: -3.75, w: 7.5, h: 4.7, sky: [.24, .235, .215], ground: [.075, .065, .055], fog: ['#2a2620', .013] },
};
for (const P of Object.values(ROOM)) P.fog = { color: P.fog[0], density: P.fog[1] };

const L = (id, kind, pos, color, power, o = {}) => ({ id, kind, pos, color, power, ...o });
const PLACES = {};
for (const id of ['home', 'or', 'ward', 'home2']) {
  const [ox, oz] = ROOM[id].at, p = (x, y, z) => [x + ox, y, z + oz];
  if (id === 'home') PLACES.home = { sky: ROOM.home.sky, ground: ROOM.home.ground, fog: ROOM.home.fog, ao: { floor: 0, h: 1.2, amt: .35 }, lights: [
    { id: 'day', kind: 'sun', dir: norm([.18, .46, -.87]), color: [1, .86, .66], power: 1.15, wrap: .3 },                    // through the window, from the street
    L('lamp', 'point', p(-1.48, 1.36, -2.33), [1, .68, .36], 2.3, { fall: .16, range: 10, wrap: .12 }),                    // the bedside lamp
    L('fill', 'point', p(-.4, 3.6, 8.4), [.55, .62, .74], .42, { fall: .05, range: 22, wrap: .5 }),                        // the open room, lifted
    L('window', 'point', p(-1.8, 3.0, -4.0), [1, .9, .72], .7, { fall: .12, range: 9, wrap: .3 }),
  ] };
  if (id === 'home2') PLACES.home2 = { sky: ROOM.home2.sky, ground: ROOM.home2.ground, fog: ROOM.home2.fog, ao: { floor: 0, h: 1.2, amt: .4 }, lights: [
    { id: 'day', kind: 'sun', dir: norm([-.2, .38, .9]), color: [.74, .82, .94], power: .9, wrap: .35 },
    L('bulb', 'point', p(-.35, 3.72, -.7), [1, .72, .42], 1.45, { fall: .14, range: 10, wrap: .15 }),
    L('fill', 'point', p(0, 3.0, -8.0), [.48, .5, .52], .55, { fall: .05, range: 22, wrap: .5 }),
    L('street', 'point', p(0, 2.4, 4.6), [1, .8, .52], .9, { fall: .1, range: 14, wrap: .35 }),
  ] };
  if (id === 'or') PLACES.or = { sky: ROOM.or.sky, ground: ROOM.or.ground, fog: ROOM.or.fog, ao: { floor: 0, h: 1.5, amt: .3 }, lights: [
    { id: 'table', kind: 'spot', pos: p(-1.35, 4.55, -1.7), dir: norm([.04, -1, .08]), cone: [26, 64], color: [.94, .97, 1], power: 3.4, fall: .055, range: 13, wrap: .05 },   // the surgical lamp
    L('corridor', 'point', p(0, 3.2, -9.2), [.7, .84, .9], 1.5, { fall: .05, range: 20, wrap: .25 }),                     // the corridor past the doors
    L('ceiling', 'point', p(1.3, 4.4, 1.6), [.7, .8, .86], .55, { fall: .06, range: 14, wrap: .5 }),
    L('monitor', 'point', p(2.85, 2.4, -2.5), [.35, .92, .58], .5, { fall: .25, range: 5, wrap: .2 }),
    L('window', 'point', p(-3.4, 2.6, 1.2), [.62, .76, .9], .55, { fall: .1, range: 8, wrap: .4 }),
  ] };
  if (id === 'ward') PLACES.ward = { sky: ROOM.ward.sky, ground: ROOM.ward.ground, fog: ROOM.ward.fog, ao: { floor: 0, h: 1.5, amt: .45 }, lights: [
    { id: 'moon', kind: 'spot', pos: p(-4.5, 3.3, .9), dir: norm([1, -.24, -.12]), cone: [38, 86], color: [.46, .62, .9], power: 1.25, fall: .09, range: 17, wrap: .35 },   // the night window
    L('desk', 'point', p(1.0, 1.62, 1.72), [1, .69, .36], 2.2, { fall: .16, range: 9, wrap: .12 }),                         // the warm pool by the beds
    L('corr1', 'point', p(-2.9, 3.15, -7.0), [.68, .84, .78], 1.25, { fall: .05, range: 16, wrap: .25 }),
    L('corr2', 'point', p(-2.9, 3.15, -12.6), [.64, .8, .74], .9, { fall: .06, range: 14, wrap: .3 }),
    L('office', 'point', p(2.25, 2.2, -5.3), [1, .78, .46], 1.05, { fall: .12, range: 8, wrap: .3 }),
    L('monitor', 'point', p(4.35, 2.55, -2.3), [.38, .9, .6], .4, { fall: .28, range: 5, wrap: .2 }),
    L('fill', 'point', p(0, 4.1, 2.0), [.3, .4, .46], .32, { fall: .05, range: 18, wrap: .6 }),
  ] };
}

// ---------- surfaces. key = Blender material name; file = assets/tex picture; tile = D per repeat (uv 4: mesh UV in D)
const F = (file, tile, color, o = {}) => ({ file, tile, color, ...o });
const FINISH = {
  // bedroom / home2
  wall_bedroom: F('bedroom_wall.jpg', 4, '#fff3de', { bump: .05, gloss: 14, grime: .45 }),
  wall_home2: F('home2_wall.jpg', 3, '#f4e6ce', { bump: .05, gloss: 12, grime: .62 }),
  floor_wood: F('floor_planks.jpg', 4, '#e0c49e', { bump: .06, gloss: 30, spec: .35, grime: .35 }),
  floor_rug: F('rug.jpg', 3, '#d8bc94', { bump: .1, gloss: 4, grime: .5 }),
  trim_wood: F('floor_planks.jpg', 1.5, '#8a6238', { bump: .04, gloss: 34, spec: .28, grime: .3 }),
  wood_furniture: F('floor_planks.jpg', 2, '#8a6034', { bump: .04, gloss: 38, spec: .3, grime: .35 }),
  wood_dark: F('floor_planks.jpg', 1.5, '#5a3a22', { bump: .04, gloss: 30, spec: .25, grime: .4 }),
  ceiling_plaster: F(null, 4, '#e6ddc8', { gloss: 6, grime: .28 }),
  ceiling_stain: F(null, 4, '#a89470', { gloss: 4, grime: .85 }),
  peel: F(null, 2, '#d8cbb4', { gloss: 8, grime: .5 }),
  window_frame: F(null, 2, '#e2d6ba', { gloss: 22, spec: .18, grime: .3 }),
  curtain: F(null, 2, '#d6c29a', { gloss: 4, grime: .28 }),
  bedding: F(null, 2, '#e4ddcc', { gloss: 4 }),
  mattress: F(null, 2, '#e0d8c2', { gloss: 4, grime: .35 }),
  sheet: F(null, 2, '#ece7d8', { gloss: 4, grime: .28 }),
  pillow: F(null, 2, '#f0ecdf', { gloss: 4, grime: .2 }),
  blanket: F(null, 2, '#7e8c84', { gloss: 5, grime: .3 }),
  pot_ceramic: F(null, 2, '#b06a46', { gloss: 30, spec: .3 }),
  picture_a: F('@picture_a', 1, '#ffffff', { emit: .12 }),
  picture_b: F('@picture_b', 1, '#ffffff', { emit: .12 }),
  picture_c: F('@picture_c', 1, '#ffffff', { emit: .12 }),
  // practicals
  lamp_warm: F(null, 1, '#ffd9a0', { emit: 2.6 }),
  lamp_fitting: F(null, 1, '#d8d0bc', { gloss: 30, spec: .3 }),
  lamp_surgical: F(null, 1, '#eef8ff', { emit: 2.2 }),
  desk_lamp_bulb: F(null, 1, '#ffe0a0', { emit: 2.4 }),
  window_glow: F(null, 1, '#ffefc8', { emit: 2.0 }),
  lamp_glow: F(null, 1, '#ffe0a0', { emit: 2.2 }),
  // exterior
  street_asphalt: F('concrete.jpg', 4, '#6a6a64', { bump: .08, gloss: 18, spec: .2, wet: .25, grime: .7 }),
  street_sidewalk: F('concrete.jpg', 3, '#b8b0a0', { bump: .06, gloss: 12, grime: .5 }),
  brick_facade: F('rust_plate.jpg', 4, '#e0b090', { bump: .08, gloss: 8, grime: .55 }),
  roof_tar: F(null, 4, '#3a3a3e', { gloss: 12, grime: .4 }),
  tree_bark: F('floor_planks.jpg', 1.2, '#6a4a34', { bump: .1, gloss: 4, grime: .5 }),
  tree_leaf: F(null, 2, '#5a7a4a', { gloss: 6, grime: .3 }),
  distant_window: F(null, 1, '#ffc888', { emit: 1.0 }),
  street_lamp: F(null, 1, '#3a3c38', { gloss: 30, spec: .3 }),
  street_lamp_glow: F(null, 1, '#ffcf90', { emit: 2.6 }),
  car_paint: F(null, 1, '#465a5e', { gloss: 70, spec: .7, wet: .3 }),
  car_glass: F(null, 1, '#2a3a44', { gloss: 90, spec: .9 }),
  sign_street: F('@sign_street', 1, '#ffffff', { emit: .55 }),
  // OR
  floor_tile_or: F('ceiling_tile.jpg', 2, '#cfe0e2', { bump: .03, gloss: 56, spec: .55, wet: .35, grime: .35 }),
  floor_concrete: F('concrete.jpg', 4, '#b8b4a8', { bump: .06, gloss: 18, grime: .5 }),
  wall_tile_or: F('or_wall.jpg', 4, '#f2f8fa', { bump: .03, gloss: 46, spec: .45, wet: .3, grime: .25 }),
  wainscot_or: F('or_wall.jpg', 2, '#b8ccd0', { bump: .03, gloss: 40, spec: .35, grime: .3 }),
  or_panel_upper: F('or_wall.jpg', 4, '#eef8fa', { bump: .025, gloss: 50, spec: .5, grime: .2 }),
  ceiling_tile: F('ceiling_tile.jpg', 2, '#e8ece6', { bump: .03, gloss: 6, grime: .3 }),
  ceiling_grid: F(null, 2, '#888e88', { gloss: 20, spec: .2 }),
  grout: F(null, 1, '#788078', { gloss: 22, spec: .2, grime: .3 }),
  corridor_wall: F('ward_wall.jpg', 4, '#d0dcd0', { bump: .04, gloss: 20, grime: .4 }),
  corridor_floor: F('concrete.jpg', 3, '#a8b0a4', { bump: .05, gloss: 24, spec: .25, grime: .5 }),
  monitor_case: F(null, 1, '#3a403e', { gloss: 50, spec: .4 }),
  monitor_screen: F('@monitor', 1, '#ffffff', { emit: .85 }),
  anaesthesia_body: F(null, 2, '#b8c0bc', { gloss: 40, spec: .35 }),
  sign_or: F('@sign_or', 1, '#ffffff', { emit: .5 }),
  sign_exit: F('@sign_exit', 1, '#ffffff', { emit: 1.2 }),
  sign_head: F('@sign_head', 1, '#ffffff', { emit: .55 }),
  clock_face: F('@clock', 1, '#ffffff', { emit: .35 }),
  clock_rim: F(null, 1, '#343634', { gloss: 40, spec: .4 }),
  xray_film: F(null, 1, '#a8c8cc', { gloss: 60, spec: .7, emit: .35 }),
  iv_bag: F(null, 1, '#e4eadc', { gloss: 40, spec: .3 }),
  iv_pole: F(null, 1, '#a8aaa4', { gloss: 55, spec: .6, wet: .2 }),
  wainscot_ward: F('ward_wall.jpg', 2, '#9ac4ac', { bump: .04, gloss: 24, spec: .2, grime: .35 }),
  // ward
  floor_tile_ward: F('ceiling_tile.jpg', 2, '#b4c8b0', { bump: .03, gloss: 40, spec: .4, wet: .3, grime: .45 }),
  wall_ward: F('ward_wall.jpg', 4, '#f2f8ee', { bump: .045, gloss: 16, grime: .45 }),
  bed_frame: F(null, 1, '#b4bcb4', { gloss: 58, spec: .55, wet: .2 }),
  curtain_ward: F(null, 2, '#9ec0b2', { gloss: 5, grime: .4 }),
  night_glass: F(null, 1, '#2a4058', { emit: .25 }),
  office_wall: F('ward_wall.jpg', 4, '#e4dcc4', { bump: .04, gloss: 14, grime: .5 }),
  office_desk: F('floor_planks.jpg', 2, '#8a6a44', { bump: .04, gloss: 30, spec: .25, grime: .35 }),
  sign_ward: F('@sign_ward', 1, '#ffffff', { emit: .5 }),
  glass_water: F(null, 1, '#d8ecec', { gloss: 90, spec: .9 }),
  paper: F(null, 1, '#ece8dc', { gloss: 4, grime: .2 }),
  // hardware / metal
  metal_dark: F(null, 1, '#34383a', { gloss: 42, spec: .5, wet: .15 }),
  metal_steel: F(null, 1, '#8e9698', { gloss: 62, spec: .7, wet: .2 }),
  surgical_steel: F(null, 1, '#b8c2c4', { gloss: 76, spec: .9, wet: .25 }),
  surgical_white: F(null, 1, '#eef2f0', { gloss: 44, spec: .4, grime: .2 }),
  instrument_steel: F(null, 1, '#c8cece', { gloss: 90, spec: 1.1 }),
  wheel_rubber: F(null, 1, '#1e2020', { gloss: 4 }),
  kit_red: F(null, 1, '#b23a30', { gloss: 34, spec: .3 }),
  // kit (small objects)
  kit_wood: F('floor_planks.jpg', .8, '#9a7040', { gloss: 28, spec: .22, grime: .3 }),
  kit_metal: F(null, 1, '#a0a6a6', { gloss: 60, spec: .7 }),
  kit_glass: F(null, 1, '#cfe4e2', { gloss: 96, spec: 1.1 }),
  kit_ceramic: F(null, 1, '#f0eadc', { gloss: 54, spec: .5 }),
  kit_paper: F(null, 1, '#f2eee2', { gloss: 3, grime: .15 }),
  kit_fabric: F(null, 1, '#b8b0a0', { gloss: 3, grime: .25 }),
  kit_rubber: F(null, 1, '#242626', { gloss: 8 }),
  kit_green: F(null, 1, '#4f7a58', { gloss: 10, grime: .25 }),
  kit_glow: F(null, 1, '#ffd9a0', { emit: 2.1 }),
  kit_brass: F(null, 1, '#c8a04a', { gloss: 78, spec: 1.1 }),
  kit_white: F(null, 1, '#f2f0e8', { gloss: 44, spec: .4 }),
  kit_dark: F(null, 1, '#2a2a2a', { gloss: 20, spec: .2 }),
  kit_steel: F(null, 1, '#b0b6b6', { gloss: 78, spec: .95 }),
  kit_red_glow: F(null, 1, '#ff5040', { emit: 1.6 }),
  head_glass: F(null, 1, '#b8d4d0', { gloss: 110, spec: 1.2, emit: .05 }),
  brain_tissue: F(null, 1, '#c49498', { gloss: 16, emit: .08 }),
  hippocampus_glow: F(null, 1, '#5affb0', { emit: 3.2 }),
  stand_metal: F(null, 1, '#8a8e8e', { gloss: 64, spec: .7 }),
};
const GLASS = new Set(['window_glass', 'glass_door', 'night_glass', 'car_glass', 'head_glass']);

// ---------- canvas pictures (signs, clock, monitors, art) so a label is readable even if a picture track never lands
const cv = (THREE, w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); draw(g, w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.NoColorSpace; t.anisotropy = 8; return t; };
const fitText = (g, text, w, h, px, fill, font = '900') => { g.fillStyle = fill; g.textAlign = 'center'; g.textBaseline = 'middle'; let n = px; do { g.font = `${font} ${n}px Arial, Helvetica, sans-serif`; n -= 2; } while (g.measureText(text).width > w * .92 && n > 8); g.fillText(text, w / 2, h / 2); };
function makeSigns(THREE) {
  return {
    '@sign_or': cv(THREE, 1024, 224, (g, w, h) => {
      g.fillStyle = '#12343c'; g.fillRect(0, 0, w, h); g.strokeStyle = '#cfe6e4'; g.lineWidth = 9; g.strokeRect(7, 7, w - 14, h - 14);
      fitText(g, 'OPERATING THEATRE', w, h * .53, 112, '#e8f4f2'); g.fillStyle = '#9fc4c0'; g.font = '600 34px Arial'; g.textAlign = 'center'; g.fillText('HARTFORD HOSPITAL  ·  STERILE AREA', w / 2, h * .84);
    }),
    '@sign_exit': cv(THREE, 512, 200, (g, w, h) => {
      g.fillStyle = '#0f5a2a'; g.fillRect(0, 0, w, h); g.strokeStyle = '#d6f0d8'; g.lineWidth = 8; g.strokeRect(6, 6, w - 12, h - 12);
      fitText(g, 'EXIT  →', w, h, 112, '#eafff0');
    }),
    '@sign_ward': cv(THREE, 1024, 224, (g, w, h) => {
      g.fillStyle = '#e8ecdf'; g.fillRect(0, 0, w, h); g.strokeStyle = '#5a7a5e'; g.lineWidth = 8; g.strokeRect(6, 6, w - 12, h - 12);
      fitText(g, 'WARD 4', w * .5, h * .48, 120, '#3f6648'); g.fillStyle = '#5a7a5e'; g.font = '600 30px Arial'; g.textAlign = 'center'; g.fillText('NIGHT DUTY  ·  QUIET PLEASE', w / 2, h * .82);
    }),
    '@sign_street': cv(THREE, 1024, 240, (g, w, h) => {
      g.fillStyle = '#6a3a24'; g.fillRect(0, 0, w, h); g.strokeStyle = '#e6c47a'; g.lineWidth = 8; g.strokeRect(6, 6, w - 12, h - 12);
      fitText(g, 'HARTFORD PHARMACY', w, h * .52, 92, '#ffdf9c'); g.fillStyle = '#e6c47a'; g.font = '600 30px Arial'; g.textAlign = 'center'; g.fillText('PRESCRIPTIONS  ·  SODA  ·  OPEN LATE', w / 2, h * .82);
    }),
    '@sign_head': cv(THREE, 640, 200, (g, w, h) => {
      g.fillStyle = '#eceade'; g.fillRect(0, 0, w, h); g.strokeStyle = '#4a5a58'; g.lineWidth = 7; g.strokeRect(5, 5, w - 10, h - 10);
      fitText(g, 'HIPPOCAMPUS', w, h * .43, 64, '#34423f'); g.fillStyle = '#4a5a58'; g.font = '600 28px Arial'; g.textAlign = 'center'; g.fillText('PATIENT H.M.  ·  BILATERAL RESECTION', w / 2, h * .75);
    }),
    '@clock': cv(THREE, 512, 512, (g, w, h) => {
      g.fillStyle = '#f2eee0'; g.beginPath(); g.arc(w / 2, h / 2, w * .48, 0, 7); g.fill();
      g.strokeStyle = '#2a2a26'; g.lineWidth = 6;
      for (let i = 0; i < 60; i++) { const a = i / 60 * Math.PI * 2, r0 = i % 5 ? w * .42 : w * .38; g.beginPath(); g.moveTo(w / 2 + Math.cos(a) * r0, h / 2 + Math.sin(a) * r0); g.lineTo(w / 2 + Math.cos(a) * w * .46, h / 2 + Math.sin(a) * w * .46); g.stroke(); }
      g.fillStyle = '#22221e'; g.font = '900 46px Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('12', w / 2, h * .2); g.fillText('3', w * .8, h / 2); g.fillText('6', w / 2, h * .8); g.fillText('9', w * .2, h / 2);
    }),
    '@monitor': cv(THREE, 640, 512, (g, w, h) => {
      g.fillStyle = '#06140c'; g.fillRect(0, 0, w, h); g.strokeStyle = '#1e4a30'; g.lineWidth = 4; g.strokeRect(6, 6, w - 12, h - 12);
      g.strokeStyle = '#62ff9a'; g.lineWidth = 5; g.beginPath(); for (let x = 0; x <= w; x += 8) { const y = h * .55 + Math.sin(x * .045) * 14 + Math.sin(x * .11) * 5 + (x % 128 < 10 ? -34 : 0); x ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke();
      g.fillStyle = '#a8ffc8'; g.font = '700 34px monospace'; g.fillText('HR  72', 24, 52); g.fillText('BP 118/76', 24, 96); g.fillStyle = '#6ce89a'; g.font = '600 26px monospace'; g.fillText('SpO2  98%', 24, 140);
      g.strokeStyle = '#2a7a4a'; g.beginPath(); g.moveTo(24, 184); g.lineTo(w - 24, 184); g.stroke();
    }),
    '@picture_a': cv(THREE, 512, 384, (g, w, h) => {
      const sky = g.createLinearGradient(0, 0, 0, h); sky.addColorStop(0, '#9ab6c4'); sky.addColorStop(.6, '#e6d2a8'); sky.addColorStop(1, '#7a8a5e'); g.fillStyle = sky; g.fillRect(0, 0, w, h);
      g.fillStyle = '#6a7a4a'; g.beginPath(); g.moveTo(0, h * .72); g.quadraticCurveTo(w * .3, h * .5, w * .55, h * .7); g.quadraticCurveTo(w * .8, h * .88, w, h * .68); g.lineTo(w, h); g.lineTo(0, h); g.fill();
      g.fillStyle = '#4a5a3a'; g.fillRect(w * .18, h * .55, 8, h * .25); g.beginPath(); g.arc(w * .22, h * .5, 30, 0, 7); g.fill();
    }),
    '@picture_b': cv(THREE, 512, 384, (g, w, h) => {
      g.fillStyle = '#d8c8a8'; g.fillRect(0, 0, w, h); g.fillStyle = '#8a5a4a'; g.beginPath(); g.ellipse(w * .5, h * .55, w * .28, h * .3, 0, 0, 7); g.fill();
      g.fillStyle = '#e8d8bc'; g.beginPath(); g.arc(w * .5, h * .5, w * .13, 0, 7); g.fill(); g.fillStyle = '#4a6a5a'; g.fillRect(w * .48, h * .58, w * .04, h * .3);
      g.strokeStyle = '#6a4a3a'; g.lineWidth = 12; g.strokeRect(0, 0, w, h);
    }),
    '@picture_c': cv(THREE, 512, 384, (g, w, h) => {
      g.fillStyle = '#b8c8c0'; g.fillRect(0, 0, w, h); g.fillStyle = '#5a7a72'; g.beginPath(); g.moveTo(0, h); g.lineTo(0, h * .62); g.lineTo(w * .35, h * .3); g.lineTo(w * .62, h * .6); g.lineTo(w, h * .42); g.lineTo(w, h); g.fill();
      g.fillStyle = '#e8e0c8'; g.beginPath(); g.arc(w * .72, h * .22, 38, 0, 7); g.fill(); g.strokeStyle = '#7a5a3a'; g.lineWidth = 14; g.strokeRect(0, 0, w, h);
    }),
  };
}

export async function buildSet(THREE, scene, opts = {}) {
  const group = new THREE.Group(); group.name = 'set.henry';
  const SH = { uShadowMap: { value: null }, uShadowMatrix: { value: new THREE.Matrix4() }, uShadowOn: { value: 0 }, uShadowTexel: { value: 1 / 2048 }, uShadowSoft: { value: 1.3 }, uShadowBias: { value: .0006 }, uSunDir: { value: new THREE.Vector3(.3, .8, .5) } };
  const rig = createLightRig(THREE, PLACES, {});
  const kit = createKit(THREE, rig, { shadow: SH, group });
  const signs = makeSigns(THREE);
  const places = {};

  // one group per place, at the film's offset; everything below is in place coordinates
  for (const id of Object.keys(ROOM)) {
    const g = new THREE.Group(); g.name = 'place.' + id;
    const [x, z] = ROOM[id].at; g.position.set(x, 0, z);
    group.add(g); places[id] = g;
    // a low fallback, replaced by the GLB: to a camera it only ever reads as the room's fog colour, never as a bare page
    const fb = new THREE.Group(); fb.name = 'previz.' + id;
    const R = ROOM[id], mid = (R.back + R.front) / 2, span = Math.abs(R.front - R.back);
    const floorM = new THREE.MeshBasicMaterial({ color: new THREE.Color().fromArray(PLACES[id].ground).multiplyScalar(1.6) });
    const wallM = new THREE.MeshBasicMaterial({ color: new THREE.Color().fromArray(PLACES[id].sky) });
    const fl = new THREE.Mesh(new THREE.PlaneGeometry(R.w, span + 10), floorM); fl.rotation.x = -Math.PI / 2; fl.position.set(0, 0, mid); fb.add(fl);
    const bw = new THREE.Mesh(new THREE.PlaneGeometry(R.w, R.h), wallM); bw.position.set(0, R.h / 2, R.back + (R.front > R.back ? .02 : -.02)); bw.rotation.y = R.front > R.back ? 0 : Math.PI; fb.add(bw);
    g.add(fb);
    // sky: seen only through the window, past open edges, at wide angles; it ends the world in the place's own colour
    const sky = kit.sky(x, z, 120, { top: '#' + new THREE.Color().fromArray(PLACES[id].sky).getHexString(), hor: '#' + new THREE.Color().fromArray(PLACES[id].sky).multiplyScalar(1.20).getHexString(), low: '#' + new THREE.Color().fromArray(PLACES[id].ground).getHexString(), cloudLit: '#' + new THREE.Color().fromArray(PLACES[id].sky).multiplyScalar(1.35).getHexString(), cloudDark: '#' + new THREE.Color().fromArray(PLACES[id].sky).multiplyScalar(.55).getHexString(), cover: .5, scale: .9 });
    g.userData.sky = sky;
  }

  const loader = new THREE.TextureLoader();
  const loadTex = async (u, wrap = true) => { try { const t = await loader.loadAsync(u); t.colorSpace = THREE.NoColorSpace; t.anisotropy = 8; if (wrap) t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; } catch { return null; } };
  const stats = { glbs: [], tex: 0, decals: 0, kit: 0 };

  const ready = (async () => {
    // textures: every picture the finishes name, plus the decal sheet
    const files = [...new Set(Object.values(FINISH).map(f => f.file).filter(f => f && !f.startsWith('@')))];
    const tex = {};
    await Promise.all([...files.map(async f => { tex[f] = await loadTex(new URL('tex/' + f, ART).href); if (tex[f]) stats.tex++; }), (async () => { tex['decals.png'] = await loadTex(new URL('tex/decals.png', ART).href, false); })()]);
    const T = f => f.startsWith('@') ? (signs[f] || null) : (tex[f] || null);
    const matCache = {};
    const finishMat = (place, key, p) => {
      const f = FINISH[key] || {};
      const col = f.color || (p?.color ? '#' + new THREE.Color().fromArray(p.color.map(v => Math.pow(v, 1 / 2.2))).getHexString() : '#8a8a8a');
      return kit.surface(place, col, { map: f.file ? T(f.file) : null, uv: f.file && f.file.startsWith('@') ? 0 : 4, tile: [f.tile || 4, f.tile || 4], bump: (f.bump || 0) * 2.1, gloss: f.gloss, spec: f.spec, wet: f.wet, grime: f.grime, emit: f.emit, ao: key.startsWith('kit_') ? .25 : 1, near: key.startsWith('kit_') ? 1.4 : 0 });
    };
    const matFor = (place, key, p) => {
      const k = place + '|' + key;
      if (matCache[k]) return matCache[k];
      let m;
      if (GLASS.has(key) && key === 'head_glass') m = new THREE.MeshBasicMaterial({ color: '#a8ccc6', transparent: true, opacity: .22, depthWrite: false, side: THREE.DoubleSide });
      else m = finishMat(place, key, p);
      matCache[k] = m; return m;
    };

    // the four place GLBs + kit + scatter, all in place coordinates
    const [glbs, kitGlb, sc] = await Promise.all([
      Promise.all(['home', 'or', 'ward', 'home2'].map(n => readGlb(THREE, new URL('set/' + n + '.glb', ART).href))),
      readGlb(THREE, new URL('set/kit.glb', ART).href),
      fetch(new URL('set/scatter.json', ART).href).then(r => r.ok ? r.json() : null).catch(() => null),
    ]);
    ['home', 'or', 'ward', 'home2'].forEach((name, i) => {
      const glb = glbs[i]; if (!glb) { console.warn('set: no ' + name + '.glb'); return; }
      const G = new THREE.Group(); G.name = 'glb.' + name; places[name].add(G);
      for (const root of glb.roots) for (const p of root.prims) {
        const key = (p.material || root.name).split('.')[0];
        if (key === 'window_glass' || key === 'glass_door' || key === 'night_glass') continue;   // the opening stays open: street/corridor read through it
        const m = matFor(name, key, p);
        const o = new THREE.Mesh(p.geometry, m); o.applyMatrix4(root.matrix); o.name = 'set.' + key; o.frustumCulled = false; G.add(o);
      }
      const fb = places[name].getObjectByName('previz.' + name); if (fb) fb.visible = false;
      stats.glbs.push(name);
    });

    if (kitGlb && sc) {
      for (const name of Object.keys(places)) {
        const S = sc[name]; if (!S) continue;
        const G = places[name];
        const km = {};
        for (const [asset, list] of Object.entries(S.instances || {})) {
          const root = kitGlb.roots.find(r => r.name === asset); if (!root || !list.length) continue;
          for (const prim of root.prims) {
            const key = (prim.material || asset).split('.')[0];
            const m = km[key] || (km[key] = matFor(name, key, prim));
            const im = new THREE.InstancedMesh(prim.geometry, m, list.length); im.name = 'kit.' + asset; im.frustumCulled = false;
            const _p = new THREE.Vector3(), _q = new THREE.Quaternion(), _s = new THREE.Vector3(), _m = new THREE.Matrix4();
            list.forEach((v, i) => { _p.set(v[0], v[1], v[2]); _q.set(v[3], v[4], v[5], v[6]); _s.set(v[7], v[8], v[9]); im.setMatrixAt(i, _m.compose(_p, _q, _s)); });
            im.instanceMatrix.needsUpdate = true; G.add(im); stats.kit += list.length;
          }
        }
        const dt = tex['decals.png'];
        if (dt && S.decals?.length && kit.decals(name, S.decals, dt, { parent: G, gain: 1.7 })) stats.decals += S.decals.length;
      }
    }
    // world textures that are not on a mesh yet (labels, art) are already in place; the rest is lit by PLACES
    return stats;
  })();

  function update(t) { rig.update(t); kit.update(t); }
  update(0);

  const marks = { home_bed: [-2.62, -2.2], or_table: [400 - 1.2, -1.8], ward_bed: [400 + 2.7, -400 - 1.7], home2_bed: [-400 - 2.62, 2.2] };
  const points = { home_lamp: [-1.48, 1.36, -2.33], or_lamp: [400 - 1.35, 4.0, -1.7], ward_lamp: [400 + 1.0, 1.62, -400 + 1.72] };
  return { name: 'henry', group, places, marks, points, lightDir: norm([.3, .78, .55]), casters: [], uniforms: SH, update, ready, rig };
}
export default { buildSet };
