export async function buildSet(THREE, scene, opts, kit) {
  const group = new THREE.Group(); group.name = 'set.henry';

  // ---- sky dome (neutral, follows the camera so it never shows an edge)
  const dome = new THREE.Mesh(
    new THREE.SphereGeometry(420, 24, 12),
    new THREE.MeshBasicMaterial({ color: 0x8fa8d0, side: THREE.BackSide })
  );
  dome.renderOrder = -10; dome.frustumCulled = false;
  dome.onBeforeRender = (_r, _s, cam) => dome.position.copy(cam.position);
  group.add(dome);

  // ---- ground (covers every place)
  const ground = new THREE.Mesh(
    new THREE.PlaneGeometry(900, 900),
    new THREE.MeshLambertMaterial({ color: 0xe8dcc6 })
  );
  ground.rotation.x = -Math.PI / 2; ground.renderOrder = -2; group.add(ground);

  // ---- inline lights: sun from front-left-top, plus practical point lights
  const sun = new THREE.DirectionalLight(0xffffff, 0.9);
  sun.position.set(12, 16, 6); sun.target.position.set(0, 0, 0);
  group.add(sun); group.add(sun.target);
  const fill = new THREE.DirectionalLight(0xa8c4e8, 0.35);
  fill.position.set(-12, 8, -6); fill.target.position.set(0, 0, 0);
  group.add(fill); group.add(fill.target);

  const PLACES = [
    { id: 'home',   at: [0, 0],     wall: 0xe6c49a, floor: 0xd4b48a, ceil: 0xf4f0e6 },
    { id: 'or',     at: [400, 0],   wall: 0xdce6f0, floor: 0xcdd6e0, ceil: 0xe8eef4 },
    { id: 'ward',   at: [400, -400],wall: 0xd8e4d8, floor: 0xd8e0d0, ceil: 0xe4efe4 },
    { id: 'home2',  at: [-400, 0],  wall: 0xe8c4a8, floor: 0xd4b08a, ceil: 0xf0e0d0 },
  ];

  const places = {}; const marks = {}; const lights = [];
  const FAR = 28;   // far end of each place, D behind the faces
  const DEEP = -FAR; // back wall z (camera side is +Z, depth goes to -Z)

  for (const P of PLACES) {
    const g = new THREE.Group(); g.name = 'place.' + P.id;
    const [x, z] = P.at;
    const wallCol = new THREE.Color(P.wall);
    const floorCol = new THREE.Color(P.floor);
    const ceilCol = new THREE.Color(P.ceil);

    // floor
    const floor = new THREE.Mesh(
      new THREE.PlaneGeometry(16, 14),
      new THREE.MeshLambertMaterial({ color: floorCol })
    );
    floor.rotation.x = -Math.PI / 2; floor.position.set(x, 0.02, z - 7); g.add(floor);

    // back wall -> far end ~28 D behind the faces (depth)
    const backWall = new THREE.Mesh(
      new THREE.PlaneGeometry(14, 9),
      new THREE.MeshLambertMaterial({ color: wallCol })
    );
    backWall.position.set(x, 4.5, z + DEEP); g.add(backWall);

    // side walls (frame the face, detail at edges)
    const sideW = new THREE.Mesh(
      new THREE.PlaneGeometry(1, 9),
      new THREE.MeshLambertMaterial({ color: wallCol })
    );
    sideW.position.set(x - 7, 4.5, z + DEEP / 2); g.add(sideW);
    const sideE = sideW.clone(); sideE.position.set(x + 7, 4.5, z + DEEP / 2); g.add(sideE);

    // ceiling
    const ceiling = new THREE.Mesh(
      new THREE.PlaneGeometry(16, 14),
      new THREE.MeshLambertMaterial({ color: ceilCol })
    );
    ceiling.rotation.x = Math.PI / 2; ceiling.position.set(x, 9, z - 7); g.add(ceiling);

    // window on the back wall -> practical light source 1 (bright rect)
    const win = new THREE.Mesh(
      new THREE.PlaneGeometry(5, 3),
      new THREE.MeshBasicMaterial({ color: 0xffffd0 })
    );
    win.position.set(x, 4.2, z + DEEP - 0.02); g.add(win);
    const winLight = new THREE.PointLight(0xffffd0, 1.2, 26);
    winLight.position.set(x, 5.6, z + DEEP - 0.5); g.add(winLight); lights.push(winLight);

    // lamp -> practical light source 2 (bright box + point light)
    const lamp = new THREE.Mesh(
      new THREE.BoxGeometry(0.9, 1.1, 0.9),
      new THREE.MeshBasicMaterial({ color: 0xfff2b0 })
    );
    lamp.position.set(x + 4.2, 2.6, z - 10); g.add(lamp);
    const lampLight = new THREE.PointLight(0xfff0c0, 1.4, 22);
    lampLight.position.set(x + 4.2, 3.0, z - 10); g.add(lampLight); lights.push(lampLight);

    // furniture near the camera = foreground detail
    const bed = new THREE.Mesh(
      new THREE.BoxGeometry(4, 1.2, 2.6),
      new THREE.MeshLambertMaterial({ color: 0x8a5a40 })
    );
    bed.position.set(x - 3.2, 0.6, z - 3); g.add(bed);
    const ns = new THREE.Mesh(
      new THREE.BoxGeometry(1, 0.95, 0.8),
      new THREE.MeshLambertMaterial({ color: 0x5a4a40 })
    );
    ns.position.set(x - 1.0, 0.48, z - 3.3); g.add(ns);
    const chair = new THREE.Mesh(
      new THREE.BoxGeometry(0.9, 1.0, 0.9),
      new THREE.MeshLambertMaterial({ color: 0x6b5a50 })
    );
    chair.position.set(x + 3.4, 0.5, z - 2.6); g.add(chair);

    // seat mark on the bed edge (sit_on)
    marks[P.id + '_bed'] = [x - 3.2, z - 2.6];

    places[P.id] = g;
    group.add(g);
  }

  // keep practical lights alive (pure in t, no state)
  for (const l of lights) { l.castShadow = false; }

  return {
    group, places, marks, points: {},
    casters: [],
    lightDir: [0.5, 0.74, 0.45],
    uniforms: {
      uSunDir: { value: new THREE.Vector3(0.5, 0.74, 0.45) },
      uLit: { value: new THREE.Vector3(1.04, 0.99, 0.9) },
      uShade: { value: new THREE.Vector3(0.6, 0.64, 0.84) },
      uShadowMap: { value: null }, uShadowMatrix: { value: new THREE.Matrix4() },
      uShadowOn: { value: 0 }, uShadowTexel: { value: 0 }, uShadowSoft: { value: 1 }, uShadowBias: { value: 0 }
    },
    update(t) { /* pure in t: nothing time-varying in the previz set */ }
  };
}
