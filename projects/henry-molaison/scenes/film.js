export default {
  _doc: 'Henry Molaison - memory. Arabic narration (who: null), Henry + Scoville + a family member act each line across four places. Build pass 1.',
  fps: 30, size: [1080, 1920], duration: 49.6, tail: 1.6, endHold: 1.0,
  world: { set: 'own', setOpts: {} },
  cast: {
    henry:   { spec: 'cast/henry.json',   at: [-1, -2],   ry: 20 },
    scoville:{ spec: 'cast/scoville.json',at: [399, -1.8], ry: 10 },
    family:  { spec: 'cast/family.json',  at: [1.2, -2.2], ry: -20 },
  },
  voice: {
    file: 'audio/clean.wav', words: 'audio/clean.json', captions: 'words',
    lines: [
      { who: null, text: 'مخك بيمثل 2% بس من وزن جسمك بس هو اللي شايل كل ذكريات حياتك وبيستهلك 20% من طاقة جسمك كل ده بـ 20 وات بس يعني أقل من أي لمبة عندك في البيت' },
      { who: null, text: 'سنة 53 شاب أمريكي اسمه هنري مولايسون عنده 27 سنة كان بيعاني من صرع شديد ملوش علاج' },
      { who: null, text: 'الدكتور ويليام سكوفيل جراح مخ في مستشفى هارتفورد قرر يشيل الجزء المسبب للصرع حتة صغيرة اسمها الحصين' },
      { who: null, text: 'العملية نجحت والصرع راح بس حصلت الكارثة' },
      { who: null, text: 'هنري فقد قدرته على تكوين أي ذكرى جديدة' },
      { who: null, text: 'يتكلم معاك عادي وبعد دقايق ينسى إنك كنت واقف قدامه' },
      { who: null, text: 'بيصحى كل يوم كأنه أول يوم في حياته' },
      { who: null, text: 'ساعتها محدش كان يعرف إن الحصين ده هو مخزن الذاكرة' },
      { who: null, text: 'الدكاترة دخلوا في منطقة مكنوش فاهمين وظيفتها أصلاً' },
      { who: null, text: 'هنري فضل عايش 55 سنة بيشوف أهله وصحابه كأنهم غرباء لأول مرة' },
      { who: null, text: 'لحد ما مات سنة 2008' },
      { who: null, text: 'ومن حالته دي العالم كله فهم الذاكرة بتشتغل إزاي' },
    ],
  },
  props: [],
  acts: {
    henry: {
      place: [
        { t: 'line:3.start', at: [401.5, -2.4], ry: 10 },
        { t: 'line:4.start', at: [399, -402], ry: 20 },
        { t: 'line:10.start', at: [-399, -2], ry: 20 },
      ],
      walk: [
        { t0: 'line:1.start+0.5', path: [[0.5, -3]], speed: 1.3 },
        { t0: 'line:2.start+0.5', path: [[-1, -2.5]], speed: 1.3 },
        { t0: 'line:5.start+0.3', path: [[397.5, -400.5]], speed: 1.3 },
        { t0: 'line:7.start+0.3', path: [[399, -402]], speed: 1.3 },
        { t0: 'line:10.start+0.5', path: [[-397.5, -3]], speed: 1.2 },
      ],
      face: [
        { t: 0, eyes: 'wide', brow: 'up', mouth: 'o' },
        { t: 'line:2.start-0.15', eyes: 'worried', brow: 'knit', mouth: 'tight' },
        { t: 'line:3.start-0.15', eyes: 'half', brow: 'off', mouth: 'rest' },
        { t: 'line:4.start-0.15', eyes: 'open', brow: 'up', mouth: 'o' },
        { t: 'line:4.word:7', eyes: 'wide', brow: 'up', mouth: 'o' },
        { t: 'line:5.start-0.15', eyes: 'confused', brow: 'worried', mouth: 'flat' },
        { t: 'line:6.start-0.15', eyes: 'smile', brow: 'on', mouth: 'smile' },
        { t: 'line:6.start+2.0', eyes: 'blank', brow: 'off', mouth: 'rest' },
        { t: 'line:7.start-0.15', eyes: 'half', brow: 'up', mouth: 'rest' },
        { t: 'line:7.start+0.6', eyes: 'wide', brow: 'worried', mouth: 'flat' },
        { t: 'line:10.start-0.15', eyes: 'sad', brow: 'worried', mouth: 'flat' },
        { t: 'line:11.start-0.15', eyes: 'rest', brow: 'down', mouth: 'rest' },
        { t: 'line:12.start-0.15', eyes: 'hope', brow: 'up', mouth: 'smile' },
      ],
      clips: [
        { clip: 'hand_to_temple', at: 'line:1.start+0.2', params: { side: 'R', hold: 1.0, out: 6 } },
        { clip: 'wince', at: 'line:2.start+0.2', params: { hold: 0.4, out: 5 } },
        { clip: 'shock_pop', at: 'line:4.word:7', params: { hold: 0.1, out: 5 } },
        { clip: 'shrug', at: 'line:5.start+0.2', params: { side: 'both', hold: 1.5, out: 6 } },
        { clip: 'talk_hands', at: 'line:6.start', params: { dur: 2.5, side: 'L' } },
        { clip: 'lean_back', at: 'line:10.start+0.2', params: { hold: 1.2, out: 6 } },
      ],
      look: [
        { t: 'line:1.start+0.3', at: [0, 2.7, 0.5] },
        { t: 'line:4.start+0.3', at: [1.2, 2.7, 0.5] },
        { t: 'line:7.start+0.3', at: [399, 2.8, -399.5] },
        { t: 'line:10.start+0.3', at: [-401, 2.7, 0.5] },
        { t: 'line:12.start+0.3', at: [0, 2.9, 6] },
      ],
    },
    scoville: {
      place: [
        { t: 'line:8.start', at: [396, -400], ry: -10 },
      ],
      walk: [
        { t0: 'line:3.start+0.3', path: [[400.5, -2.8]], speed: 2.6 },
        { t0: 'line:8.start+0.3', path: [[397.5, -401]], speed: 1.3 },
      ],
      face: [
        { t: 'line:3.start-0.15', eyes: 'stare', brow: 'on', mouth: 'flat' },
        { t: 'line:8.start-0.15', eyes: 'worried', brow: 'knit', mouth: 'tight' },
        { t: 'line:9.start-0.15', eyes: 'wide', brow: 'worried', mouth: 'flat' },
      ],
      clips: [
        { clip: 'point', at: 'line:3.start+0.2', params: { side: 'R', dir: [0, 0.15, 1], hold: 1.0, out: 6 } },
        { clip: 'hand_to_temple', at: 'line:8.start+0.2', params: { side: 'L', hold: 1.0, out: 6 } },
        { clip: 'lean_back', at: 'line:9.start+0.2', params: { hold: 1.0, out: 6 } },
      ],
      look: [
        { t: 'line:3.start+0.3', at: [401.5, 2.7, 0.5] },
        { t: 'line:8.start+0.3', at: [399, 2.7, -401.5] },
        { t: 'line:9.start+0.3', at: [399, 2.7, -401.5] },
      ],
    },
    family: {
      place: [
        { t: 'line:4.start', at: [401, -402.2], ry: -20 },
        { t: 'line:10.start', at: [-401, -2.2], ry: -20 },
      ],
      walk: [
        { t0: 'line:2.start+0.3', path: [[0.2, -4]], speed: 1.3 },
        { t0: 'line:6.start+0.3', path: [[399.5, -400.8]], speed: 1.3 },
        { t0: 'line:6.start+2.3', path: [[401, -402.2]], speed: 2.6 },
        { t0: 'line:10.start+0.3', path: [[-399.5, -3.8]], speed: 1.2 },
      ],
      face: [
        { t: 'line:2.start-0.15', eyes: 'worried', brow: 'knit', mouth: 'flat' },
        { t: 'line:6.start-0.15', eyes: 'smile', brow: 'on', mouth: 'smile' },
        { t: 'line:6.start+2.0', eyes: 'worried', brow: 'knit', mouth: 'flat' },
        { t: 'line:10.start-0.15', eyes: 'stare', brow: 'up', mouth: 'o' },
      ],
      clips: [
        { clip: 'hand_to_temple', at: 'line:6.start+2.2', params: { side: 'R', hold: 1.0, out: 6 } },
      ],
      look: [
        { t: 'line:2.start+0.3', at: [-1, 2.7, 0.5] },
        { t: 'line:10.start+0.3', at: [-399, 2.7, 0.5] },
      ],
    },
  },
  shots: [
    // Pass 2 (camera) — 28 clause-level shots per SHOT_PLAN + ricksclips grammar.
    // All cameras on the FRONT (+Z) side of the characters so faces are visible (fixes back-of-head).
    // Home2 cameras flipped from -Z to +Z. No orbit (swings behind). ECU/macro kept at ~7 D so set stays visible.
    // C01 wide_establish (home) 0.00-1.94
    { t0: 0, t1: 1.94, camera: { move: 'park', pos: [-0.5, 3.0, 14], target: [-1, 2.0, -2], fov: 32 } },
    // C02 dolly_push_in (home) 1.94-3.75
    { t0: 1.94, t1: 3.75, camera: { move: 'push', from: { pos: [0.5, 2.0, 12], target: [0, 2.2, -2], fov: 26 }, to: { pos: [0.5, 2.0, 10], target: [0, 2.2, -2], fov: 26 } } },
    // C03 macro_insert (home) 3.75-6.08
    { t0: 3.75, t1: 6.08, camera: { move: 'push', from: { pos: [-0.5, 2.2, 8], target: [-1, 2.4, -2], fov: 22 }, to: { pos: [-0.5, 2.2, 7], target: [-1, 2.4, -2], fov: 22 } } },
    // C04 crane_down (home) 6.08-8.04 — push high to low
    { t0: 6.08, t1: 8.04, camera: { move: 'push', from: { pos: [0, 4.5, 11], target: [0, 2.2, -2], fov: 26 }, to: { pos: [0, 2.0, 9], target: [0, 2.2, -2], fov: 26 } } },
    // C05 ots (home) 8.04-9.23 — two-shot, Henry foreground left, family right
    { t0: 8.04, t1: 9.23, camera: { move: 'push', from: { pos: [-3, 2.2, 8], target: [0, 2.2, -2], fov: 26 }, to: { pos: [-2.5, 2.2, 7], target: [0, 2.2, -2], fov: 26 } } },
    // C06 low_tilt_up (home) 9.23-11.68
    { t0: 9.23, t1: 11.68, camera: { move: 'park', pos: [0.5, 1.0, 10], target: [-1, 3.0, -2], fov: 28 } },
    // C07 crane_up (home) 11.68-13.38 — push low to high
    { t0: 11.68, t1: 13.38, camera: { move: 'push', from: { pos: [0, 1.8, 10], target: [-1, 2.2, -2], fov: 26 }, to: { pos: [0, 3.5, 12], target: [-1, 2.2, -2], fov: 26 } } },
    // C08 ecu_face (home) 13.38-14.69 — close but ~7 D so set stays visible (fixes p03 95% fill)
    { t0: 13.38, t1: 14.69, camera: { move: 'push', from: { pos: [-0.5, 2.0, 7.5], target: [-1, 2.4, -2], fov: 24 }, to: { pos: [-0.5, 2.0, 6.5], target: [-1, 2.4, -2], fov: 24 } } },
    // C09 ground_track (home) 14.69-16.00 — lateral push along Henry's walk
    { t0: 14.69, t1: 16.0, camera: { move: 'push', from: { pos: [-2.5, 1.8, 9], target: [-1, 2.2, -2], fov: 26 }, to: { pos: [1.5, 1.8, 9], target: [-1, 2.2, -2], fov: 26 } } },
    // C10 orbit_reveal→frontal push (OR) 16.00-18.03
    { t0: 16.0, t1: 18.03, camera: { move: 'push', from: { pos: [398, 2.0, 10], target: [399, 2.2, -2], fov: 26 }, to: { pos: [398, 2.0, 8.5], target: [399, 2.2, -2], fov: 26 } } },
    // C11 wide_establish (OR) 18.03-19.68
    { t0: 18.03, t1: 19.68, camera: { move: 'park', pos: [400, 3.5, 14], target: [400, 2.0, -2], fov: 32 } },
    // C12 macro_insert (OR) 19.68-21.71
    { t0: 19.68, t1: 21.71, camera: { move: 'push', from: { pos: [400, 2.2, 8], target: [401, 2.4, -2], fov: 22 }, to: { pos: [400, 2.2, 7], target: [401, 2.4, -2], fov: 22 } } },
    // C13 low_tilt_up (OR) 21.71-23.33
    { t0: 21.71, t1: 23.33, camera: { move: 'park', pos: [399, 1.2, 10], target: [400, 3.0, -2], fov: 28 } },
    // C14 crane_up (ward) 23.33-25.25 — push low to high, front side
    { t0: 23.33, t1: 25.25, camera: { move: 'push', from: { pos: [399, 1.8, -390], target: [399, 2.2, -402], fov: 26 }, to: { pos: [399, 3.5, -388], target: [399, 2.2, -402], fov: 26 } } },
    // C15 ots (ward) 25.25-26.64 — two-shot, family foreground, Henry beyond
    { t0: 25.25, t1: 26.64, camera: { move: 'push', from: { pos: [402, 2.2, -392], target: [399, 2.2, -402], fov: 26 }, to: { pos: [401.5, 2.2, -393], target: [399, 2.2, -402], fov: 26 } } },
    // C16 dolly_push_in (ward) 26.64-28.28 — pushes in as Henry walks
    { t0: 26.64, t1: 28.28, camera: { move: 'push', from: { pos: [398, 2.0, -390], target: [398, 2.2, -401], fov: 26 }, to: { pos: [398, 2.0, -392], target: [398, 2.2, -401], fov: 26 } } },
    // C17 macro_insert (ward) 28.28-30.22
    { t0: 28.28, t1: 30.22, camera: { move: 'push', from: { pos: [399, 2.2, -393], target: [399, 2.4, -401], fov: 22 }, to: { pos: [399, 2.2, -394], target: [399, 2.4, -401], fov: 22 } } },
    // C18 wide_establish (ward) 30.22-31.69 — wide, all four in frame (fixes p08 edge cut)
    { t0: 30.22, t1: 31.69, camera: { move: 'park', pos: [400, 3.5, -386], target: [400, 2.0, -402], fov: 32 } },
    // C19 crane_down (ward) 31.69-33.45 — push high to low
    { t0: 31.69, t1: 33.45, camera: { move: 'push', from: { pos: [399, 4.0, -390], target: [399, 2.2, -402], fov: 26 }, to: { pos: [399, 2.0, -392], target: [399, 2.2, -402], fov: 26 } } },
    // C20 orbit_reveal→frontal push (ward) 33.45-35.45
    { t0: 33.45, t1: 35.45, camera: { move: 'push', from: { pos: [398, 2.0, -390], target: [397, 2.2, -401], fov: 26 }, to: { pos: [398, 2.0, -392], target: [397, 2.2, -401], fov: 26 } } },
    // C21 wide_establish (ward) 35.45-36.60
    { t0: 35.45, t1: 36.6, camera: { move: 'park', pos: [397, 3.0, -388], target: [397, 2.2, -401], fov: 30 } },
    // C22 ground_track (ward) 36.60-38.41 — lateral push along Scoville's walk
    { t0: 36.6, t1: 38.41, camera: { move: 'push', from: { pos: [395, 1.8, -390], target: [397, 2.2, -401], fov: 26 }, to: { pos: [399, 1.8, -390], target: [397, 2.2, -401], fov: 26 } } },
    // C23 ecu_face (ward) 38.41-40.45 — close but ~7-8 D so set stays visible
    { t0: 38.41, t1: 40.45, camera: { move: 'push', from: { pos: [397, 2.0, -393], target: [397, 2.4, -401], fov: 24 }, to: { pos: [397, 2.0, -394], target: [397, 2.4, -401], fov: 24 } } },
    // C24 dolly_push_in (home2) 40.45-42.50 — FRONT SIDE (+Z), fixes back-of-head
    { t0: 40.45, t1: 42.5, camera: { move: 'push', from: { pos: [-399, 2.0, 10], target: [-399, 2.2, -2], fov: 26 }, to: { pos: [-399, 2.0, 8.5], target: [-399, 2.2, -2], fov: 26 } } },
    // C25 macro_insert (home2) 42.50-44.42 — FRONT, on family face (fixes p05)
    { t0: 42.5, t1: 44.42, camera: { move: 'push', from: { pos: [-400, 2.2, 8], target: [-400, 2.4, -3], fov: 22 }, to: { pos: [-400, 2.2, 7], target: [-400, 2.4, -3], fov: 22 } } },
    // C26 crane_down (home2) 44.42-46.72 — push high to low, FRONT side
    { t0: 44.42, t1: 46.72, camera: { move: 'push', from: { pos: [-400, 4.0, 10], target: [-400, 2.2, -2], fov: 26 }, to: { pos: [-400, 2.0, 8], target: [-400, 2.2, -2], fov: 26 } } },
    // C27 orbit_reveal→frontal push (home2) 46.72-48.28
    { t0: 46.72, t1: 48.28, camera: { move: 'push', from: { pos: [-399, 2.0, 10], target: [-399, 2.2, -2], fov: 26 }, to: { pos: [-399, 2.0, 8.5], target: [-399, 2.2, -2], fov: 26 } } },
    // C28 wide_establish (home2) 48.28-49.21 — held final shot
    { t0: 48.28, t1: 49.21, camera: { move: 'park', pos: [-400, 3.5, 14], target: [-400, 2.0, -2], fov: 32 } },
  ],
  captions: 'words',
};
