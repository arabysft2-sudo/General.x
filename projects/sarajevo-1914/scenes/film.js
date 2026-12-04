export default {
  _doc: 'Sarajevo 1914 - One Wrong Turn. Arabic narration (who: null), Franz + Sophie + driver + Gavrilo act each line across five places. Build pass 1, ROUND 4 (blind critic NO on r1+r2+r3 — grey-ball FIXED in r3, so the 3-same-gap stop does NOT trigger; r3 NO is on NEW gaps: C12 still a headless torso (r3 camera 2.3 D = too close), ending still 4x same two-shot, map tiles never read as a map, C15 empty wall+sign sliver, C23 no car, C24 no pistol, close-ups still cutting faces. R4: C12 to far diagonal corner (whole Franz); C02 map stage -> street crane_up; ending re-targeted to DIFFERENT subjects per clause (C30 driver, C31 Sophie, C32 Gavrilo, C33 wheel); C23 target midpoint Gavrilo+car; C24 closer at hand level; C15 pulled back incl. car; C03/C08/C10/C16/C17/C25/C27 pulled back/retargeted; calendar plane enlarged. Voice LOCKED: 158 words, 64.46s. captions: words at TOP LEVEL.',
  fps: 30, size: [1080, 1920], duration: 64.46, tail: 1.6, endHold: 1.0,
  world: { set: 'own', setOpts: {} },
  cast: {
    franz:   { spec: 'cast/franz.json',   at: [0.3, -1.0],   ry: 0 },
    sophie:  { spec: 'cast/sophie.json',  at: [-0.6, -1.0],  ry: 0 },
    driver:  { spec: 'cast/driver.json',  at: [0.9, 0.4],    ry: 0 },
    gavrilo: { spec: 'cast/gavrilo.json', at: [402.8, -402.5], ry: -30 },
  },
  voice: {
    file: 'audio/clean.wav', words: 'audio/clean.json', captions: 'words',
    lines: [
      { who: null, text: 'في يوم واحد غلطة واحدة' },
      { who: null, text: 'صغيرة ولّعت العالم كله' },
      { who: null, text: '28 يونيو 1914' },
      { who: null, text: 'مدينة سراييفو الأرشيدوق فرانز فرديناند' },
      { who: null, text: 'ولي عهد إمبراطورية النمسا والمجر' },
      { who: null, text: 'ركب عربية مكشوفة مع مراته صوفيا' },
      { who: null, text: 'في زيارة رسمية الصبح بدري' },
      { who: null, text: 'واحد رمى قنبلة على العربية' },
      { who: null, text: 'بس القنبلة وقعت على الأرض وانفجرت' },
      { who: null, text: 'وراهم ونجا الأرشيدوق' },
      { who: null, text: 'راح يكمل يومه وراح يزور الجرحى' },
      { who: null, text: 'في المستشفى وهو راجع من المستشفى' },
      { who: null, text: 'السواق غلط في الطريق' },
      { who: null, text: 'بدل ما يكمل على طول' },
      { who: null, text: 'دخل شارع فرانز جوزيف' },
      { who: null, text: 'الشارع الغلط واكتشف الغلطة' },
      { who: null, text: 'فوقف العربية عشان يرجع' },
      { who: null, text: 'والصدفة الغريبة جافريلو برينسيب' },
      { who: null, text: 'الشاب اللي كان من ضمن اللي' },
      { who: null, text: 'خططوا يغتالوه كان واقف قدام' },
      { who: null, text: 'محل بقالة في نفس الشارع' },
      { who: null, text: 'وكان خلاص فقد الأمل ومشي' },
      { who: null, text: 'لقى العربية واقفة قدامه على بعد' },
      { who: null, text: 'مترين طلع المسدس' },
      { who: null, text: 'وضرب رصاصتين' },
      { who: null, text: 'الأولى في رقبة الأرشيدوق' },
      { who: null, text: 'والتانية في بطن صوفيا' },
      { who: null, text: 'ماتوا الاتنين في نفس اليوم' },
      { who: null, text: 'الغلطة دي لفة غلط في شارع' },
      { who: null, text: 'كانت الشرارة النمسا أعلنت الحرب' },
      { who: null, text: 'على صربيا والتحالفات جرت أوروبا' },
      { who: null, text: 'كلها وبدأت الحرب العالمية الأولى' },
      { who: null, text: '20 مليون ماتوا' },
      { who: null, text: 'غلطة واحدة غيرت التاريخ كله' },
    ],
  },
  props: [
    { id: 'pistol', kind: 'pistol', owner: 'gavrilo', in: 'hidden', at: [402.8, 1.8, -402.5], rot: [0, 0, 0], keys: [
      { t: 'line:24.start', in: 'hand:R', fetch: true },
      { t: 'line:26.start', in: 'hidden', stow: true },
    ]},
  ],
  acts: {
    franz: {
      place: [
        { t: 'line:11.start', at: [398, -1.5], ry: 0 },
        { t: 'line:12.start', at: [400.5, 0.5], ry: 0 },
        { t: 'line:13.start', at: [399.5, -400.5], ry: 0 },
      ],
      walk: [
        { t0: 'line:11.start+0.3', path: [[398.5, -1.0]], speed: 1.3 },
        { t0: 'line:12.start+0.3', path: [[400.3, 0.8]], speed: 1.3 },
        { t0: 'line:6.start+0.3', path: [[0.4, -0.8]], speed: 1.2 },
      ],
      face: [
        { t: 0, eyes: 'open', brow: 'up', mouth: 'smile' },
        { t: 'line:5.start-0.15', eyes: 'smile', brow: 'on', mouth: 'smile' },
        { t: 'line:8.start-0.15', eyes: 'wide', brow: 'up', mouth: 'o' },
        { t: 'line:10.start-0.15', eyes: 'wide', brow: 'worried', mouth: 'o' },
        { t: 'line:11.start-0.15', eyes: 'smile', brow: 'on', mouth: 'smile' },
        { t: 'line:16.start-0.15', eyes: 'wide', brow: 'worried', mouth: 'o' },
        { t: 'line:26.start-0.15', eyes: 'wide', brow: 'up', mouth: 'o' },
        { t: 'line:28.start-0.15', eyes: 'half', brow: 'down', mouth: 'flat' },
      ],
      clips: [
        { clip: 'hand_to_temple', at: 'line:1.start+0.2', params: { side: 'R', hold: 1.0, out: 6 } },
        { clip: 'wince', at: 'line:8.start+0.2', params: { hold: 0.4, out: 5 } },
        { clip: 'shock_pop', at: 'line:10.start+0.2', params: { hold: 0.1, out: 5 } },
        { clip: 'shrug', at: 'line:16.start+0.2', params: { side: 'both', hold: 1.2, out: 6 } },
        { clip: 'lean_back', at: 'line:26.start+0.2', params: { hold: 1.0, out: 6 } },
      ],
      look: [
        { t: 'line:1.start+0.3', at: [0, 2.7, 6] },
        { t: 'line:5.start+0.3', at: [0, 2.7, 6] },
        { t: 'line:8.start+0.3', at: [-1, 2.5, -3] },
        { t: 'line:11.start+0.3', at: [398, 2.5, -3] },
        { t: 'line:13.start+0.3', at: [400.4, 2.5, -399] },
      ],
    },
    sophie: {
      place: [
        { t: 'line:13.start', at: [398.8, -400.5], ry: 0 },
      ],
      walk: [
        { t0: 'line:6.start+0.3', path: [[-0.4, -0.8]], speed: 1.2 },
      ],
      face: [
        { t: 'line:6.start-0.15', eyes: 'smile', brow: 'on', mouth: 'smile' },
        { t: 'line:8.start-0.15', eyes: 'wide', brow: 'worried', mouth: 'o' },
        { t: 'line:10.start-0.15', eyes: 'wide', brow: 'up', mouth: 'o' },
        { t: 'line:11.start-0.15', eyes: 'smile', brow: 'on', mouth: 'smile' },
        { t: 'line:27.start-0.15', eyes: 'half', brow: 'down', mouth: 'flat' },
      ],
      clips: [
        { clip: 'hand_to_temple', at: 'line:10.start+0.2', params: { side: 'L', hold: 1.0, out: 6 } },
        { clip: 'lean_back', at: 'line:27.start+0.2', params: { hold: 1.0, out: 6 } },
      ],
      look: [
        { t: 'line:6.start+0.3', at: [0.3, 2.7, 6] },
        { t: 'line:10.start+0.3', at: [0.3, 2.5, -3] },
      ],
    },
    driver: {
      place: [
        { t: 'line:12.start', at: [401, 0.5], ry: 0 },
        { t: 'line:13.start', at: [400.4, -399.8], ry: 0 },
      ],
      walk: [
        { t0: 'line:12.start+0.3', path: [[400.8, 0.6]], speed: 1.3 },
      ],
      face: [
        { t: 'line:13.start-0.15', eyes: 'confused', brow: 'worried', mouth: 'flat' },
        { t: 'line:16.start-0.15', eyes: 'wide', brow: 'worried', mouth: 'o' },
        { t: 'line:17.start-0.15', eyes: 'wide', brow: 'up', mouth: 'tight' },
      ],
      clips: [
        { clip: 'point', at: 'line:13.start+0.2', params: { side: 'R', dir: [0, 0.15, 1], hold: 1.0, out: 6 } },
        { clip: 'hand_to_temple', at: 'line:16.start+0.2', params: { side: 'R', hold: 1.0, out: 6 } },
        { clip: 'shock_pop', at: 'line:17.start+0.2', params: { hold: 0.1, out: 5 } },
      ],
      look: [
        { t: 'line:13.start+0.3', at: [400.4, 2.5, -390] },
        { t: 'line:16.start+0.3', at: [400.4, 2.5, -390] },
      ],
    },
    gavrilo: {
      place: [
        { t: 'line:19.start', at: [-400, -0.5], ry: 0 },
        { t: 'line:20.start', at: [402.8, -402.5], ry: -30 },
      ],
      walk: [
        { t0: 'line:18.start+0.3', path: [[402.5, -402.0]], speed: 1.2 },
        { t0: 'line:22.start+0.3', path: [[403.0, -401.5]], speed: 1.2 },
        { t0: 'line:23.start+0.3', path: [[402.3, -401.8]], speed: 2.0 },
        { t0: 'line:24.start+0.2', path: [[401.8, -401.5]], speed: 1.5 },
      ],
      face: [
        { t: 'line:18.start-0.15', eyes: 'stare', brow: 'on', mouth: 'flat' },
        { t: 'line:19.start-0.15', eyes: 'worried', brow: 'knit', mouth: 'tight' },
        { t: 'line:22.start-0.15', eyes: 'sad', brow: 'down', mouth: 'flat' },
        { t: 'line:23.start-0.15', eyes: 'wide', brow: 'up', mouth: 'o' },
        { t: 'line:24.start-0.15', eyes: 'stare', brow: 'on', mouth: 'tight' },
        { t: 'line:25.start-0.15', eyes: 'wide', brow: 'worried', mouth: 'o' },
      ],
      clips: [
        { clip: 'talk_hands', at: 'line:19.start', params: { dur: 1.2, side: 'L' } },
        { clip: 'lean_back', at: 'line:22.start+0.2', params: { hold: 1.0, out: 6 } },
        { clip: 'shock_pop', at: 'line:23.start+0.2', params: { hold: 0.1, out: 5 } },
        { clip: 'point', at: 'line:24.start+0.2', params: { side: 'R', dir: [0, 0.1, 1], hold: 0.8, out: 5, prop: 'pistol' } },
      ],
      look: [
        { t: 'line:18.start+0.3', at: [400, 2.5, -400] },
        { t: 'line:22.start+0.3', at: [404, 2.0, -400] },
        { t: 'line:23.start+0.3', at: [399.5, 2.0, -400.5] },
        { t: 'line:24.start+0.3', at: [399.5, 2.2, -400.5] },
      ],
    },
  },
  shots: [
    // C01 dolly_push_in (street) 0-1.84 — on the steering wheel, mid-action from frame 0
    { t0: 0, t1: 1.84, camera: { move: 'push', from: { pos: [0.5, 2.0, 7], target: [-0.45, 1.5, 0.1], fov: 26 }, to: { pos: [0.5, 2.0, 6], target: [-0.45, 1.5, 0.1], fov: 26 } } },
    // C02 crane_up (street) 1.84-4.66 — path low to high over the street and the open car (r4: map stage never read as a map — dominoes+counter on a blank wall; the spark now plays on the street/car)
    { t0: 1.84, t1: 4.66, camera: { move: 'path', keys: [{ t: 1.84, pos: [0, 1.5, 8], target: [0, 1.0, -1], fov: 30 }, { t: 4.66, pos: [0, 4.5, 10], target: [0, 1.0, -1], fov: 30 }] } },
    // C03 macro_insert (street) 4.66-6.98 — on the wall calendar, 28 JUNE 1914 (r4: pulled back + fov 24 + bigger calendar plane so 'JUNE 1914' is not cut at the edges)
    { t0: 4.66, t1: 6.98, camera: { move: 'push', from: { pos: [-1.6, 2.2, 2.0], target: [-1.6, 2.2, -3.55], fov: 24 }, to: { pos: [-1.6, 2.2, 1.5], target: [-1.6, 2.2, -3.55], fov: 24 } } },
    // C04 crane_down (street) 6.98-9.63 — push high to low over the red roofs and bridge
    { t0: 6.98, t1: 9.63, camera: { move: 'push', from: { pos: [0, 6.0, 14], target: [0, 2.0, -1], fov: 28 }, to: { pos: [0, 3.0, 11], target: [0, 2.0, -1], fov: 28 } } },
    // C05 low_tilt_up (street) 9.63-11.67 — park still, low heroic angle on Franz (r4: target lowered so faces sit above the caption band — r3 caption crossed faces)
    { t0: 9.63, t1: 11.67, still: true, camera: { move: 'park', pos: [0.5, 1.2, 12], target: [0.3, 2.2, -1], fov: 28 } },
    // C06 ground_track (street) 11.67-13.47 — follow Franz in the motorcade (r4: camOffset z 8->10, r3 faces cut at both edges)
    { t0: 11.67, t1: 13.47, camera: { move: 'follow', who: 'franz', camOffset: [-1.5, 2.0, 10], look: [0, 2.2, 0], fov: 26 } },
    // C07 dolly_push_in (street) 13.47-15.45 — push on the motorcade
    { t0: 13.47, t1: 15.45, camera: { move: 'push', from: { pos: [0, 2.2, 11], target: [0, 2.0, -1], fov: 26 }, to: { pos: [0, 2.2, 9], target: [0, 2.0, -1], fov: 26 } } },
    // C08 ots (street) 15.45-17.04 — park still, over Franz's shoulder toward the crowd (r4: pulled back to 6.0 D — r3 'قنبلة على' was colliding faces with a third cut in half)
    { t0: 15.45, t1: 17.04, still: true, camera: { move: 'park', pos: [0.8, 2.5, 6.0], target: [-0.5, 2.0, -3], fov: 26 } },
    // C09 crane_down (street) 17.04-18.64 — push high to low, following the bomb
    { t0: 17.04, t1: 18.64, camera: { move: 'push', from: { pos: [0, 4.5, 10], target: [0, 1.0, -2], fov: 26 }, to: { pos: [0, 1.8, 8], target: [0, 1.0, -2], fov: 26 } } },
    // C10 ecu_face (street) 18.64-20.50 — push close on Franz's shocked face (r4: pulled back to 10/9 D — r3 extreme close-up, cap cut)
    { t0: 18.64, t1: 20.5, camera: { move: 'push', from: { pos: [0.3, 2.4, 10], target: [0.3, 2.2, -1], fov: 24 }, to: { pos: [0.3, 2.4, 9], target: [0.3, 2.2, -1], fov: 24 } } },
    // C11 wide_establish (hospital) 20.50-22.28 — park still, wide ward, Franz walking between beds
    { t0: 20.5, t1: 22.28, still: true, camera: { move: 'park', pos: [403.5, 3.0, 2.5], target: [398.5, 1.5, -1.5], fov: 32 } },
    // C12 dolly_push_in (hospital) 22.28-24.62 — push inside the ward on Franz walking to the car (r4: r3 camera was 2.3 D from Franz = headless torso; new camera at the far diagonal corner, 5.3 D -> 3.9 D, whole figure + ward in frame)
    { t0: 22.28, t1: 24.62, camera: { move: 'push', from: { pos: [404.0, 3.0, -3.0], target: [400.3, 1.5, 0.8], fov: 26 }, to: { pos: [403.0, 2.8, -2.0], target: [400.3, 1.5, 0.8], fov: 26 } } },
    // C13 ots (corner) 24.62-26.22 — park still, over the driver's shoulder at the fork
    { t0: 24.62, t1: 26.22, still: true, camera: { move: 'park', pos: [403.0, 2.5, -390], target: [399.0, 2.0, -403], fov: 26 } },
    // C14 crane_up (corner) 26.22-27.53 — push low to high over the fork
    { t0: 26.22, t1: 27.53, camera: { move: 'push', from: { pos: [400, 1.8, -390], target: [400, 2.0, -401], fov: 28 }, to: { pos: [400, 4.0, -388], target: [400, 2.0, -401], fov: 28 } } },
    // C15 low_tilt_up (corner) 27.53-28.99 — park still, low tilt up to the blue FRANZ JOSEF STR. sign (r4: pulled back + target lowered so the WHOLE sign and the car below are in frame — r3 was a blank wall + 'RANZ J' sliver)
    { t0: 27.53, t1: 28.99, still: true, camera: { move: 'park', pos: [401.8, 2.0, -396], target: [400.5, 2.5, -402], fov: 28 } },
    // C16 ecu_face (corner) 28.99-31.06 — push close on the driver's panicked face (r4: pulled back to ~6.6 D + target lowered — r3 extreme close-up, cap cut)
    { t0: 28.99, t1: 31.06, camera: { move: 'push', from: { pos: [404.0, 2.4, -393], target: [400.4, 2.0, -399.8], fov: 24 }, to: { pos: [403.5, 2.4, -394], target: [400.4, 2.0, -399.8], fov: 24 } } },
    // C17 macro_insert (corner) 31.06-32.61 — push macro on the gear lever / steering wheel inside the car (r4: retargeted to the car interior [399.5,1.5,-400.5] — r3 targeted the driver's face = extreme close-up with cap cut)
    { t0: 31.06, t1: 32.61, camera: { move: 'push', from: { pos: [402.0, 2.2, -395], target: [399.5, 1.5, -400.5], fov: 24 }, to: { pos: [401.5, 2.2, -396.5], target: [399.5, 1.5, -400.5], fov: 24 } } },
    // C18 orbit_reveal (corner) 32.61-34.75 — orbit narrow front arc on Gavrilo (faces stay visible)
    { t0: 32.61, t1: 34.75, camera: { move: 'orbit', who: 'gavrilo', az0: -10, az1: 20, el: 8, dist: 9, height: 2.5, fov: 26 } },
    // C19 dolly_push_in (room) 34.75-36.02 — push on the conspirators' map table (flashback)
    { t0: 34.75, t1: 36.02, camera: { move: 'push', from: { pos: [-400, 2.8, 7], target: [-400, 1.8, -0.5], fov: 26 }, to: { pos: [-400, 2.8, 5.5], target: [-400, 1.8, -0.5], fov: 26 } } },
    // C20 wide_establish (corner) 36.02-37.90 — park still, wide deli shopfront
    { t0: 36.02, t1: 37.9, still: true, camera: { move: 'park', pos: [402, 3.0, -395], target: [402.8, 2.0, -403], fov: 32 } },
    // C21 dolly_push_in (corner) 37.90-39.52 — push on Gavrilo at the deli
    { t0: 37.9, t1: 39.52, camera: { move: 'push', from: { pos: [402.8, 2.2, -396], target: [402.8, 2.2, -402.5], fov: 26 }, to: { pos: [402.8, 2.2, -397.5], target: [402.8, 2.2, -402.5], fov: 26 } } },
    // C22 ground_track (corner) 39.52-41.42 — follow Gavrilo walking away, hopeless (r4: camOffset z 8->10, more room around him)
    { t0: 39.52, t1: 41.42, camera: { move: 'follow', who: 'gavrilo', camOffset: [2, 2.0, 10], look: [0, 2.0, 0], fov: 26 } },
    // C23 crane_down (corner) 41.42-43.02 — push high to low on Gavrilo AND the car (r4: target moved to the midpoint [400.9,1.5,-401.15] + fov 30 + pulled back — r3 framed Gavrilo alone, the car was out of frame though the clause is about finding it)
    { t0: 41.42, t1: 43.02, camera: { move: 'push', from: { pos: [401, 4.0, -393], target: [400.9, 1.5, -401.15], fov: 30 }, to: { pos: [401, 3.0, -395], target: [400.9, 1.5, -401.15], fov: 30 } } },
    // C24 dolly_push_in (corner) 43.02-44.51 — push on Gavrilo's hand raising the pistol (r4: closer, 3.5 D, aim at hand level y=1.8 — r3 framed his torso at 5 D and the pistol was invisible though the clause is about drawing it)
    { t0: 43.02, t1: 44.51, camera: { move: 'push', from: { pos: [401.8, 2.0, -396.5], target: [401.8, 1.8, -401.5], fov: 24 }, to: { pos: [401.8, 2.0, -398], target: [401.8, 1.8, -401.5], fov: 24 } } },
    // C25 ots (corner) 44.51-46.13 — park still, over Gavrilo's shoulder toward the car (r4: pulled back + shifted so the foreground figure is whole, not a half face at the edge — r3 tile had no caption + half a face)
    { t0: 44.51, t1: 46.13, still: true, camera: { move: 'park', pos: [404.0, 2.5, -395], target: [399.5, 2.0, -401], fov: 26 } },
    // C26 macro_insert (corner) 46.13-47.55 — push macro low on the ground where the helmet fell
    { t0: 46.13, t1: 47.55, camera: { move: 'push', from: { pos: [399.5, 2.2, -396], target: [399.5, 2.0, -400.5], fov: 24 }, to: { pos: [399.5, 2.2, -397.5], target: [399.5, 2.0, -400.5], fov: 24 } } },
    // C27 dolly_push_in (corner) 47.55-48.99 — push on Sophie slumping (r4: pulled back to z -392/-394 + target lowered — r3 cut the officer at the right edge)
    { t0: 47.55, t1: 48.99, camera: { move: 'push', from: { pos: [398.8, 2.2, -392], target: [398.8, 1.7, -400.5], fov: 26 }, to: { pos: [398.8, 2.2, -394], target: [398.8, 1.7, -400.5], fov: 26 } } },
    // C28 wide_establish (corner) 48.99-50.70 — park still, silent wide of the frozen motorcade
    { t0: 48.99, t1: 50.7, still: true, camera: { move: 'park', pos: [400, 3.5, -390], target: [400, 2.0, -401], fov: 32 } },
    // C29 dolly_push_in (corner) 50.70-52.98 — push on the car group from the side, the wrong turn's aftermath (r2: moved off map stage, which rendered as the corner)
    { t0: 50.7, t1: 52.98, camera: { move: 'push', from: { pos: [396, 2.5, -395], target: [400, 2.0, -401], fov: 26 }, to: { pos: [397, 2.5, -397], target: [400, 2.0, -401], fov: 26 } } },
    // C30 crane_down (corner) 52.98-55.29 — push high to low on the DRIVER at the wheel (r4: ending re-targeted — each ending clause now has a DIFFERENT subject: C30 driver, C31 Sophie, C32 Gavrilo, C33 wheel; r3 repeated one Franz-close two-shot 4x)
    { t0: 52.98, t1: 55.29, camera: { move: 'push', from: { pos: [403, 6.0, -392], target: [400.4, 1.7, -399.8], fov: 28 }, to: { pos: [403, 3.0, -395], target: [400.4, 1.7, -399.8], fov: 28 } } },
    // C31 crane_up (corner) 55.29-57.66 — path low to high on SOPHIE in the car (r4: ending re-targeted — C31 subject is Sophie, not the group)
    { t0: 55.29, t1: 57.66, camera: { move: 'path', keys: [{ t: 55.29, pos: [397, 2.0, -394], target: [398.8, 1.7, -400.5], fov: 30 }, { t: 57.66, pos: [397, 4.5, -390], target: [398.8, 1.7, -400.5], fov: 30 }] } },
    // C32 low_tilt_up (corner) 57.66-60.21 — park still, low tilt up on GAVRILO standing apart (r4: ending re-targeted — C32 subject is Gavrilo, not the group)
    { t0: 57.66, t1: 60.21, still: true, camera: { move: 'park', pos: [404, 1.8, -394], target: [401.8, 2.2, -401.5], fov: 28 } },
    // C33 macro_insert (corner) 60.21-62.18 — push macro on the car's steering wheel detail (r2: moved off map stage)
    { t0: 60.21, t1: 62.18, camera: { move: 'push', from: { pos: [399.5, 1.8, -396], target: [399.5, 1.5, -400.5], fov: 22 }, to: { pos: [399.5, 1.8, -397.5], target: [399.5, 1.5, -400.5], fov: 22 } } },
    // C34 dolly_push_in (street) 62.18-64.46 — push on the turned steering wheel, burning horizon behind; held closing shot
    { t0: 62.18, t1: 64.46, camera: { move: 'push', from: { pos: [0.5, 2.2, 8], target: [-0.45, 1.6, 0.1], fov: 26 }, to: { pos: [0.5, 2.2, 6.5], target: [-0.45, 1.6, 0.1], fov: 26 } } },
  ],
  captions: 'words',
};
