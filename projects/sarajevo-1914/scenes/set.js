// scenes/set.js: Sarajevo 1914 — five places (Pass 1, build).
// HONESTY: this is a previz-grade set built from primitives + kit surfaces. No .glb exists yet
// for this new project (no Blender build has run). Pass 3 rebuilds the set in Blender 5.2.3
// (blender/build_set.py) and verifies fresh .glb. The places, lights and practicals below are
// the design Pass 3 must realise; Pass 1 only needs them to render with depth, practicals
// and space behind the faces.
// Coordinates: every place is built around its own origin in three.js axes (1 unit = 1 D);
// groups sit at the film's offsets (400 D apart). Ground y = 0, camera side is +Z.
import { readGlb } from '../../../cartoon/world/look/glb.js';
import { createLightRig } from '../../../cartoon/world/look/lights.js';
import { createKit } from '../../../cartoon/world/look/rigkit.js';

const ART = new URL('../assets/', import.meta.url);
const hex = h => { const n = parseInt(h.replace('#', ''), 16); return [(n >> 16 & 255) / 255, (n >> 8 & 255) / 255, (n & 255) / 255]; };
const norm = v => { const l = Math.hypot(...v) || 1; return v.map(x => x / l); };
const AT = { sarajevo_street: [0, 0], military_hospital: [400, 0], franz_josef_corner: [400, -400], conspirator_room: [-400, 0], world_map_stage: [-400, -400] };

// ---------- the five places, their sizes and where their light comes from
const ROOM = {
  sarajevo_street:    { at: AT.sarajevo_street,    back: -4.0, front: 4.0,  w: 10,  h: 5.0, sky: [.42, .36, .28], ground: [.16, .13, .10], fog: ['#3a2f22', .010] },
  military_hospital:  { at: AT.military_hospital,  back: -4.0, front: 3.5,  w: 9,   h: 4.6, sky: [.45, .55, .60], ground: [.35, .38, .36], fog: ['#8fa5a0', .010] },
  franz_josef_corner: { at: AT.franz_josef_corner, back: -4.0, front: 4.0,  w: 9,   h: 5.0, sky: [.40, .34, .26], ground: [.15, .12, .09], fog: ['#362c20', .011] },
  conspirator_room:   { at: AT.conspirator_room,   back: -3.5, front: 3.0,  w: 7,   h: 4.0, sky: [.08, .10, .16], ground: [.05, .04, .04], fog: ['#0c1018', .018] },
  world_map_stage:    { at: AT.world_map_stage,    back: -4.5, front: 4.0,  w: 12,  h: 5.0, sky: [.45, .18, .12], ground: [.10, .06, .05], fog: ['#2a1008', .012] },
};
for (const P of Object.values(ROOM)) P.fog = { color: P.fog[0], density: P.fog[1] };

const L = (id, kind, pos, color, power, o = {}) => ({ id, kind, pos, color, power, ...o });
const PLACES = {};
for (const id of Object.keys(ROOM)) {
  const [ox, oz] = ROOM[id].at, p = (x, y, z) => [x + ox, y, z + oz];
  if (id === 'sarajevo_street') PLACES.sarajevo_street = { sky: ROOM.sarajevo_street.sky, ground: ROOM.sarajevo_street.ground, fog: ROOM.sarajevo_street.fog, ao: { floor: 0, h: 1.2, amt: .35 }, lights: [
    { id: 'sun', kind: 'sun', dir: norm([.35, .55, -.75]), color: [1, .88, .68], power: 1.2, wrap: .3 },
    L('lamp1', 'point', p(-3.2, 2.6, -1.5), [1, .72, .4], 2.0, { fall: .14, range: 12, wrap: .15 }),
    L('lamp2', 'point', p(3.2, 2.6, -1.5), [1, .72, .4], 1.8, { fall: .14, range: 12, wrap: .15 }),
    L('fill', 'point', p(0, 3.6, 8.0), [.55, .6, .72], .45, { fall: .05, range: 22, wrap: .5 }),
    L('shop', 'point', p(-2.5, 2.2, -3.8), [1, .85, .6], 1.2, { fall: .12, range: 9, wrap: .3 }),
  ] };
  if (id === 'military_hospital') PLACES.military_hospital = { sky: ROOM.military_hospital.sky, ground: ROOM.military_hospital.ground, fog: ROOM.military_hospital.fog, ao: { floor: 0, h: 1.5, amt: .45 }, lights: [
    { id: 'win', kind: 'sun', dir: norm([-.4, .5, -.7]), color: [.75, .85, .95], power: 1.2, wrap: .35 },
    L('desk', 'point', p(1.0, 1.6, 1.7), [1, .69, .36], 2.2, { fall: .16, range: 9, wrap: .12 }),
    L('corr', 'point', p(0, 3.2, -7.0), [.68, .84, .78], 1.25, { fall: .05, range: 16, wrap: .25 }),
    L('fill', 'point', p(0, 4.0, 2.0), [.35, .42, .48], .8, { fall: .05, range: 18, wrap: .6 }),
  ] };
  if (id === 'franz_josef_corner') PLACES.franz_josef_corner = { sky: ROOM.franz_josef_corner.sky, ground: ROOM.franz_josef_corner.ground, fog: ROOM.franz_josef_corner.fog, ao: { floor: 0, h: 1.2, amt: .4 }, lights: [
    { id: 'sun', kind: 'sun', dir: norm([.3, .5, -.8]), color: [1, .86, .66], power: 1.1, wrap: .3 },
    L('lamp', 'point', p(0, 2.8, -2.0), [1, .72, .4], 2.0, { fall: .14, range: 12, wrap: .15 }),
    L('deli', 'point', p(2.8, 2.2, -3.6), [1, .85, .6], 1.6, { fall: .12, range: 9, wrap: .3 }),
    L('fill', 'point', p(0, 3.4, 8.0), [.55, .6, .72], .45, { fall: .05, range: 22, wrap: .5 }),
  ] };
  if (id === 'conspirator_room') PLACES.conspirator_room = { sky: ROOM.conspirator_room.sky, ground: ROOM.conspirator_room.ground, fog: ROOM.conspirator_room.fog, ao: { floor: 0, h: 1.2, amt: .5 }, lights: [
    L('lamp', 'point', p(0, 1.9, -0.5), [1, .7, .38], 2.6, { fall: .16, range: 8, wrap: .12 }),
    L('win', 'point', p(-2.8, 2.6, -3.0), [.45, .6, .95], .9, { fall: .1, range: 9, wrap: .3 }),
    L('fill', 'point', p(0, 3.2, 3.0), [.3, .34, .45], .4, { fall: .05, range: 14, wrap: .5 }),
  ] };
  if (id === 'world_map_stage') PLACES.world_map_stage = { sky: ROOM.world_map_stage.sky, ground: ROOM.world_map_stage.ground, fog: ROOM.world_map_stage.fog, ao: { floor: 0, h: 1.2, amt: .35 }, lights: [
    { id: 'mapglow', kind: 'point', pos: p(0, 2.5, -1.0), color: [1, .35, .2], power: 2.4, fall: .1, range: 16, wrap: .2 },
    L('lamp', 'point', p(-3.5, 2.8, -2.0), [1, .7, .4], 1.6, { fall: .14, range: 12, wrap: .15 }),
    L('fill', 'point', p(0, 4.0, 6.0), [.5, .35, .3], .5, { fall: .05, range: 20, wrap: .5 }),
  ] };
}

// ---------- surfaces (colour-only for Pass 1; textures are generated in Pass 3)
const F = (color, o = {}) => ({ color, ...o });
const FINISH = {
  facade_brick: F('#b0785a', { bump: .08, gloss: 8, grime: .55 }),
  facade_plaster: F('#e0cfa8', { bump: .05, gloss: 10, grime: .4 }),
  facade_stone: F('#9a8a72', { bump: .07, gloss: 12, grime: .5 }),
  roof_red: F('#8a3a28', { bump: .06, gloss: 10, grime: .4 }),
  street_asphalt: F('#6a6a64', { bump: .08, gloss: 18, spec: .2, wet: .25, grime: .7 }),
  street_sidewalk: F('#b8b0a0', { bump: .06, gloss: 12, grime: .5 }),
  car_paint: F('#1e2126', { gloss: 70, spec: .7 }),
  car_brass: F('#c8a04a', { gloss: 78, spec: 1.1 }),
  car_glass: F('#2a3a44', { gloss: 90, spec: .9 }),
  wheel_rubber: F('#1e2020', { gloss: 4 }),
  wood_dark: F('#5a3a22', { bump: .04, gloss: 30, spec: .25, grime: .4 }),
  wood_furniture: F('#8a6034', { bump: .04, gloss: 38, spec: .3, grime: .35 }),
  floor_wood: F('#e0c49e', { bump: .06, gloss: 30, spec: .35, grime: .35 }),
  floor_tile: F('#b4c8b0', { bump: .03, gloss: 40, spec: .4, wet: .3, grime: .45 }),
  wall_ward: F('#f2f8ee', { bump: .045, gloss: 16, grime: .45 }),
  bedding: F('#e4ddcc', { gloss: 4 }),
  blanket: F('#7e8c84', { gloss: 5, grime: .3 }),
  metal_dark: F('#34383a', { gloss: 42, spec: .5 }),
  metal_steel: F('#8e9698', { gloss: 62, spec: .7 }),
  lamp_warm: F('#ffd9a0', { emit: 2.6 }),
  lamp_glow: F('#ffe0a0', { emit: 2.2 }),
  window_glow: F('#ffefc8', { emit: 2.0 }),
  sign_blue: F('#1e3a6e', { emit: .55 }),
  sign_deli: F('#6a3a24', { emit: .5 }),
  map_paper: F('#e8dcc0', { gloss: 6, grime: .3 }),
  domino_red: F('#b23a30', { gloss: 34, spec: .3 }),
  domino_blue: F('#2a3a6e', { gloss: 34, spec: .3 }),
  domino_white: F('#f2f0e8', { gloss: 34, spec: .3 }),
  helmet_steel: F('#6a7074', { gloss: 60, spec: .7 }),
  trench_earth: F('#5a4632', { bump: .1, gloss: 4, grime: .6 }),
  counter_brass: F('#c8a04a', { gloss: 78, spec: 1.1 }),
  paper: F('#ece8dc', { gloss: 4, grime: .2 }),
  kit_white: F('#f2f0e8', { gloss: 44, spec: .4 }),
};

// ---------- canvas pictures (signs, calendar, map, counter) so labels read even before textures land
const cv = (THREE, w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); draw(g, w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.NoColorSpace; t.anisotropy = 8; return t; };
const fitText = (g, text, w, h, px, fill, font = '900') => { g.fillStyle = fill; g.textAlign = 'center'; g.textBaseline = 'middle'; let n = px; do { g.font = `${font} ${n}px Arial, Helvetica, sans-serif`; n -= 2; } while (g.measureText(text).width > w * .92 && n > 8); g.fillText(text, w / 2, h / 2); };
function makeSigns(THREE) {
  return {
    '@sign_franz': cv(THREE, 1024, 224, (g, w, h) => {
      g.fillStyle = '#1e3a6e'; g.fillRect(0, 0, w, h); g.strokeStyle = '#e8f4f2'; g.lineWidth = 9; g.strokeRect(7, 7, w - 14, h - 14);
      fitText(g, 'FRANZ JOSEF STR.', w, h * .55, 104, '#e8f4f2'); g.fillStyle = '#9fc4e0'; g.font = '600 30px Arial'; g.textAlign = 'center'; g.fillText('SARAJEVO  ·  1914', w / 2, h * .85);
    }),
    '@sign_deli': cv(THREE, 1024, 240, (g, w, h) => {
      g.fillStyle = '#6a3a24'; g.fillRect(0, 0, w, h); g.strokeStyle = '#e6c47a'; g.lineWidth = 8; g.strokeRect(6, 6, w - 12, h - 12);
      fitText(g, "SCHILLER'S DELI", w, h * .52, 96, '#ffdf9c'); g.fillStyle = '#e6c47a'; g.font = '600 30px Arial'; g.textAlign = 'center'; g.fillText('SANDWICHES  ·  SARAJEVO', w / 2, h * .82);
    }),
    '@calendar': cv(THREE, 512, 640, (g, w, h) => {
      g.fillStyle = '#f2eee0'; g.fillRect(0, 0, w, h); g.strokeStyle = '#3a3a3a'; g.lineWidth = 8; g.strokeRect(4, 4, w - 8, h - 8);
      g.fillStyle = '#8a2a20'; g.fillRect(0, 0, w, h * .18); fitText(g, 'JUNE 1914', w, h * .18, 64, '#f2eee0');
      g.fillStyle = '#22221e'; g.font = '900 220px Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('28', w / 2, h * .58);
      g.fillStyle = '#5a5a5a'; g.font = '600 44px Arial'; g.fillText('SUNDAY', w / 2, h * .85);
    }),
    '@map_europe': cv(THREE, 1024, 768, (g, w, h) => {
      g.fillStyle = '#e8dcc0'; g.fillRect(0, 0, w, h);
      g.fillStyle = '#b23a30'; g.fillRect(w * .42, h * .3, w * .22, h * .28);           // Austria-Hungary (red)
      g.fillStyle = '#2a5a8a'; g.fillRect(w * .18, h * .22, w * .2, h * .3);            // France (blue)
      g.fillStyle = '#3a7a4a'; g.fillRect(w * .3, h * .12, w * .22, h * .2);            // Germany (green)
      g.fillStyle = '#c8a04a'; g.fillRect(w * .66, h * .35, w * .16, h * .22);          // Russia (gold)
      g.fillStyle = '#8a6a9a'; g.fillRect(w * .6, h * .6, w * .14, h * .18);            // Serbia (purple)
      g.strokeStyle = '#3a2a1a'; g.lineWidth = 6; g.strokeRect(0, 0, w, h);
      g.fillStyle = '#3a2a1a'; g.font = '900 56px Arial'; g.textAlign = 'center'; g.fillText('EUROPE  ·  1914', w / 2, h * .08);
    }),
    '@counter': cv(THREE, 1024, 256, (g, w, h) => {
      g.fillStyle = '#1a1a1a'; g.fillRect(0, 0, w, h); g.strokeStyle = '#c8a04a'; g.lineWidth = 8; g.strokeRect(6, 6, w - 12, h - 12);
      fitText(g, '20,000,000', w, h, 150, '#f2eee2');
    }),
  };
}

export async function buildSet(THREE, scene, opts = {}) {
  const group = new THREE.Group(); group.name = 'set.sarajevo';
  const SH = { uShadowMap: { value: null }, uShadowMatrix: { value: new THREE.Matrix4() }, uShadowOn: { value: 0 }, uShadowTexel: { value: 1 / 2048 }, uShadowSoft: { value: 1.3 }, uShadowBias: { value: .0006 }, uSunDir: { value: new THREE.Vector3(.3, .8, .5) } };
  const rig = createLightRig(THREE, PLACES, {});
  const kit = createKit(THREE, rig, { shadow: SH, group });
  const signs = makeSigns(THREE);
  const places = {};

  // small helpers: box / cylinder / plane meshes with a kit.surface material, in place coordinates
  const matCache = {};
  const matFor = (place, key) => {
    const k = place + '|' + key;
    if (matCache[k]) return matCache[k];
    const f = FINISH[key] || {};
    const m = kit.surface(place, f.color || '#8a8a8a', { bump: (f.bump || 0) * 2.1, gloss: f.gloss, spec: f.spec, wet: f.wet, grime: f.grime, emit: f.emit, ao: 1 });
    matCache[k] = m; return m;
  };
  const box = (place, g, key, w, h, d, x, y, z, ry = 0) => {
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), matFor(place, key));
    m.position.set(x, y, z); m.rotation.y = ry; m.name = 'set.' + key; m.frustumCulled = false; g.add(m); return m;
  };
  const cyl = (place, g, key, rTop, rBot, h, x, y, z, seg = 12) => {
    const m = new THREE.Mesh(new THREE.CylinderGeometry(rTop, rBot, h, seg), matFor(place, key));
    m.position.set(x, y, z); m.name = 'set.' + key; m.frustumCulled = false; g.add(m); return m;
  };
  const plane = (place, g, tex, w, h, x, y, z, ry = 0) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex }));
    m.position.set(x, y, z); m.rotation.y = ry; m.name = 'set.sign'; m.frustumCulled = false; g.add(m); return m;
  };

  for (const id of Object.keys(ROOM)) {
    const g = new THREE.Group(); g.name = 'place.' + id;
    const [x, z] = ROOM[id].at; g.position.set(x, 0, z);
    group.add(g); places[id] = g;
    // previz fallback: floor + back wall in the place's own colours (never a bare page)
    const fb = new THREE.Group(); fb.name = 'previz.' + id;
    const R = ROOM[id], mid = (R.back + R.front) / 2, span = Math.abs(R.front - R.back);
    const floorM = new THREE.MeshBasicMaterial({ color: new THREE.Color().fromArray(PLACES[id].ground).multiplyScalar(1.6) });
    const wallM = new THREE.MeshBasicMaterial({ color: new THREE.Color().fromArray(PLACES[id].sky) });
    const fl = new THREE.Mesh(new THREE.PlaneGeometry(R.w, span + 10), floorM); fl.rotation.x = -Math.PI / 2; fl.position.set(0, 0, mid); fb.add(fl);
    const bw = new THREE.Mesh(new THREE.PlaneGeometry(R.w, R.h), wallM); bw.position.set(0, R.h / 2, R.back + (R.front > R.back ? .02 : -.02)); bw.rotation.y = R.front > R.back ? 0 : Math.PI; fb.add(bw);
    g.add(fb);
    const sky = kit.sky(x, z, 120, { top: '#' + new THREE.Color().fromArray(PLACES[id].sky).getHexString(), hor: '#' + new THREE.Color().fromArray(PLACES[id].sky).multiplyScalar(1.20).getHexString(), low: '#' + new THREE.Color().fromArray(PLACES[id].ground).getHexString(), cloudLit: '#' + new THREE.Color().fromArray(PLACES[id].sky).multiplyScalar(1.35).getHexString(), cloudDark: '#' + new THREE.Color().fromArray(PLACES[id].sky).multiplyScalar(.55).getHexString(), cover: .5, scale: .9 });
    g.userData.sky = sky;
  }

  const stats = { glbs: [], kit: 0 };
  const ready = (async () => {
    // ---- sarajevo_street: facades, red roofs, stone bridge, the 1914 open car, lamps, flags, calendar
    {
      const g = places.sarajevo_street;
      box('sarajevo_street', g, 'facade_brick', 3.2, 4.2, 0.6, -3.4, 2.1, -3.6);
      box('sarajevo_street', g, 'roof_red', 3.4, 0.5, 0.8, -3.4, 4.5, -3.6);
      box('sarajevo_street', g, 'facade_plaster', 3.0, 3.8, 0.6, 0.2, 1.9, -3.7);
      box('sarajevo_street', g, 'roof_red', 3.2, 0.5, 0.8, 0.2, 4.05, -3.7);
      box('sarajevo_street', g, 'facade_stone', 3.0, 4.4, 0.6, 3.4, 2.2, -3.6);
      box('sarajevo_street', g, 'roof_red', 3.2, 0.5, 0.8, 3.4, 4.65, -3.6);
      box('sarajevo_street', g, 'facade_stone', 8.0, 1.2, 0.8, 0, 0.6, -3.9);           // stone bridge base
      // the 1914 open car (body + seats + brass lamps + steering wheel + wheels)
      box('sarajevo_street', g, 'car_paint', 1.9, 0.55, 3.4, 0, 0.75, -1.0);
      box('sarajevo_street', g, 'car_paint', 1.7, 0.5, 1.4, 0, 1.15, -1.8);
      box('sarajevo_street', g, 'wood_dark', 1.5, 0.12, 1.2, 0, 1.05, -0.6);
      const wheel = new THREE.Mesh(new THREE.TorusGeometry(0.32, 0.05, 8, 20), matFor('sarajevo_street', 'wood_dark'));
      wheel.position.set(-0.45, 1.35, 0.1); wheel.rotation.x = 0.4; wheel.name = 'set.steering_wheel'; wheel.frustumCulled = false; g.add(wheel);
      for (const [wx, wz] of [[-0.85, -2.2], [0.85, -2.2], [-0.85, 0.2], [0.85, 0.2]]) {
        const w = cyl('sarajevo_street', g, 'wheel_rubber', 0.34, 0.34, 0.16, wx, 0.34, wz, 16); w.rotation.z = Math.PI / 2;
      }
      cyl('sarajevo_street', g, 'car_brass', 0.09, 0.09, 0.12, -0.7, 1.15, -2.7, 10);
      cyl('sarajevo_street', g, 'car_brass', 0.09, 0.09, 0.12, 0.7, 1.15, -2.7, 10);
      // street lamps + flags + calendar plane
      cyl('sarajevo_street', g, 'metal_dark', 0.06, 0.08, 2.8, -3.2, 1.4, -1.5);
      const lampBall = new THREE.Mesh(new THREE.SphereGeometry(0.16, 12, 10), matFor('sarajevo_street', 'lamp_warm'));
      lampBall.position.set(-3.2, 2.95, -1.5); lampBall.name = 'set.lamp'; lampBall.frustumCulled = false; g.add(lampBall);
      cyl('sarajevo_street', g, 'metal_dark', 0.06, 0.08, 2.8, 3.2, 1.4, -1.5);
      const lampBall2 = new THREE.Mesh(new THREE.SphereGeometry(0.16, 12, 10), matFor('sarajevo_street', 'lamp_warm'));
      lampBall2.position.set(3.2, 2.95, -1.5); lampBall2.name = 'set.lamp'; lampBall2.frustumCulled = false; g.add(lampBall2);
      plane('sarajevo_street', g, signs['@calendar'], 1.4, 1.75, -1.6, 2.2, -3.55, 0);   // r4: enlarged 1.1x1.4 -> 1.4x1.75 so 'JUNE 1914' reads without cut edges
    }
    // ---- military_hospital: ward beds, desk lamp, stone gate, corridor
    {
      const g = places.military_hospital;
      for (const [bx, bz] of [[-2.6, -2.2], [-2.6, 0.2], [2.6, -2.2], [2.6, 0.2]]) {
        box('military_hospital', g, 'metal_steel', 1.0, 0.5, 2.2, bx, 0.45, bz);
        box('military_hospital', g, 'bedding', 0.95, 0.18, 2.1, bx, 0.78, bz);
        box('military_hospital', g, 'blanket', 0.95, 0.1, 1.2, bx, 0.9, bz + 0.4);
        box('military_hospital', g, 'bedding', 0.5, 0.16, 0.4, bx, 0.95, bz - 0.8);
      }
      box('military_hospital', g, 'wood_furniture', 1.6, 0.75, 0.8, 1.0, 0.38, 1.7);
      const dl = new THREE.Mesh(new THREE.SphereGeometry(0.12, 12, 10), matFor('military_hospital', 'lamp_warm'));
      dl.position.set(1.0, 1.0, 1.7); dl.name = 'set.lamp'; dl.frustumCulled = false; g.add(dl);
      box('military_hospital', g, 'facade_stone', 0.5, 3.2, 0.5, -2.2, 1.6, -3.8);
      box('military_hospital', g, 'facade_stone', 0.5, 3.2, 0.5, 2.2, 1.6, -3.8);
      box('military_hospital', g, 'facade_stone', 4.9, 0.6, 0.5, 0, 3.2, -3.8);
      box('military_hospital', g, 'wall_ward', 8.5, 3.0, 0.3, 0, 1.5, 2.8);
    }
    // ---- franz_josef_corner: blue sign, deli shopfront, fork, buildings
    {
      const g = places.franz_josef_corner;
      plane('franz_josef_corner', g, signs['@sign_franz'], 2.2, 0.48, 1.8, 3.0, -3.55, 0);
      box('franz_josef_corner', g, 'facade_brick', 3.0, 4.0, 0.6, -3.2, 2.0, -3.6);
      box('franz_josef_corner', g, 'facade_plaster', 3.0, 3.6, 0.6, 3.2, 1.8, -3.6);
      // Schiller's Deli shopfront: counter + glowing window + sign
      box('franz_josef_corner', g, 'wood_furniture', 2.6, 1.0, 0.8, 2.8, 0.5, -3.2);
      plane('franz_josef_corner', g, signs['@sign_deli'], 2.2, 0.52, 2.8, 2.4, -3.55, 0);
      const win = new THREE.Mesh(new THREE.PlaneGeometry(2.0, 1.2), matFor('franz_josef_corner', 'window_glow'));
      win.position.set(2.8, 1.7, -3.58); win.name = 'set.window'; win.frustumCulled = false; g.add(win);
      cyl('franz_josef_corner', g, 'metal_dark', 0.06, 0.08, 2.8, 0, 1.4, -2.0);
      const lb = new THREE.Mesh(new THREE.SphereGeometry(0.16, 12, 10), matFor('franz_josef_corner', 'lamp_warm'));
      lb.position.set(0, 2.95, -2.0); lb.name = 'set.lamp'; lb.frustumCulled = false; g.add(lb);
      // the car (same 1914 open car, stopped at the corner)
      box('franz_josef_corner', g, 'car_paint', 1.9, 0.55, 3.4, -0.5, 0.75, -0.5);
      box('franz_josef_corner', g, 'car_paint', 1.7, 0.5, 1.4, -0.5, 1.15, -1.3);
      for (const [wx, wz] of [[-1.35, -1.7], [0.35, -1.7], [-1.35, 0.7], [0.35, 0.7]]) {
        const w = cyl('franz_josef_corner', g, 'wheel_rubber', 0.34, 0.34, 0.16, wx, 0.34, wz, 16); w.rotation.z = Math.PI / 2;
      }
    }
    // ---- conspirator_room: table, map, lamp, chairs (flashback, dark blue)
    {
      const g = places.conspirator_room;
      box('conspirator_room', g, 'wood_furniture', 2.4, 0.1, 1.4, 0, 0.75, -0.5);
      for (const [lx, lz] of [[-1.1, -1.0], [1.1, -1.0], [-1.1, 0.0], [1.1, 0.0]]) box('conspirator_room', g, 'wood_dark', 0.08, 0.75, 0.08, lx, 0.38, lz);
      plane('conspirator_room', g, signs['@map_europe'], 1.8, 1.35, 0, 0.82, -0.5, -Math.PI / 2);
      cyl('conspirator_room', g, 'metal_dark', 0.05, 0.12, 0.5, 0.9, 1.05, -0.5);
      const ll = new THREE.Mesh(new THREE.SphereGeometry(0.11, 12, 10), matFor('conspirator_room', 'lamp_warm'));
      ll.position.set(0.9, 1.35, -0.5); ll.name = 'set.lamp'; ll.frustumCulled = false; g.add(ll);
      for (const [cx, cz] of [[-1.6, -0.5], [1.6, -0.5], [0, -1.8]]) {
        box('conspirator_room', g, 'wood_dark', 0.5, 0.08, 0.5, cx, 0.45, cz);
        box('conspirator_room', g, 'wood_dark', 0.5, 0.5, 0.08, cx, 0.75, cz - 0.25);
      }
      box('conspirator_room', g, 'wall_ward', 6.5, 3.2, 0.3, 0, 1.6, -3.3);
    }
    // ---- world_map_stage: map table, dominoes, counter, helmets, trenches
    {
      const g = places.world_map_stage;
      box('world_map_stage', g, 'wood_furniture', 5.0, 0.2, 3.2, 0, 0.8, -1.0);
      plane('world_map_stage', g, signs['@map_europe'], 4.4, 3.3, 0, 0.92, -1.0, -Math.PI / 2);
      // domino chain (red / blue / white) lying flat on the map table (r3: standing dominoes read as floating bars from above)
      const domCols = ['domino_red', 'domino_blue', 'domino_white', 'domino_red', 'domino_blue', 'domino_red', 'domino_white', 'domino_blue'];
      domCols.forEach((key, i) => {
        const d = box('world_map_stage', g, key, 0.5, 0.12, 1.1, -3.5 + i * 0.95, 0.98, -1.0);
        d.rotation.y = (i % 2 ? 1 : -1) * 0.12;
      });
      // mechanical counter with the 20,000,000 face
      box('world_map_stage', g, 'counter_brass', 2.4, 0.7, 0.5, 0, 1.3, -3.2);
      plane('world_map_stage', g, signs['@counter'], 2.2, 0.55, 0, 1.3, -2.93, 0);
      // helmets in a row + trench earth
      for (let i = 0; i < 5; i++) {
        const hm = new THREE.Mesh(new THREE.SphereGeometry(0.32, 12, 8, 0, Math.PI * 2, 0, Math.PI / 2), matFor('world_map_stage', 'helmet_steel'));
        hm.position.set(-3.2 + i * 1.6, 0.32, 2.2); hm.name = 'set.helmet'; hm.frustumCulled = false; g.add(hm);
      }
      box('world_map_stage', g, 'trench_earth', 9.0, 0.8, 1.2, 0, 0.4, 2.6);
      box('world_map_stage', g, 'trench_earth', 9.0, 0.5, 0.8, 0, 0.25, 1.6);
    }

    // .glb attempt (none exist yet for this new project — Pass 3 builds them; warn, keep previz)
    const names = ['sarajevo_street', 'military_hospital', 'franz_josef_corner', 'conspirator_room', 'world_map_stage'];
    for (const n of names) {
      const glb = await readGlb(THREE, new URL('set/' + n + '.glb', ART).href).catch(() => null);
      if (glb) { stats.glbs.push(n); } else { console.warn('set: no ' + n + '.glb yet (Pass 3 builds it)'); }
    }
    return stats;
  })();

  function update(t) { rig.update(t); kit.update(t); }
  update(0);

  const marks = { street_car: [0, -1.0], hospital_bed: [400 - 2.6, -2.2], corner_car: [400 - 0.5, -0.5], deli_front: [400 + 2.8, -3.2], table: [-400, -0.5], map_table: [-400, -1.0] };
  const points = { street_lamp: [-3.2, 2.95, -1.5], hospital_lamp: [400 + 1.0, 1.0, 1.7], corner_lamp: [400, 2.95, -2.0], room_lamp: [-400 + 0.9, 1.35, -0.5], map_glow: [-400, 2.5, -1.0] };
  return { name: 'sarajevo', group, places, marks, points, lightDir: norm([.3, .78, .55]), casters: [], uniforms: SH, update, ready, rig };
}
export default { buildSet };
