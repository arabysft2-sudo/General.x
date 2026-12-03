// H.M. — Henry Molaison (General.x, Pass 1 Build)
// 49.600 s, 144 words, 4 lines (narrator). 1488 frames @ 30 fps.
// Camera: ONE movement for the whole Short — slow push-in only (araby's direction).
// One shot per line, hard cuts on line starts.
export default {
  fps: 30,
  size: [1080, 1920],
  duration: 49.6,

  world: {
    set: {
      name: "hartford_ward",
      sky: "indoor",
      ground: [{ kind: "floor", color: "#b8c4b0", x: [-30, 30], z: [-3, 6], tile: 4 }],
      walls: [
        {
          x: 0, z: -3, w: 14, h: 9, th: 8, ry: 0, color: "#d8e0d0", tex: "plaster",
          door: { x: -3, h: 3.3, color: "#2f5a4a" },
          windows: [{ x: 2, y: 0.9, w: 5, h: 2.8 }]
        }
      ],
      boxes: [
        { size: [2.2, 0.9, 1.1], at: [0, 0, -1.5], color: "#f6f2ee", tex: "planks" },
        { size: [0.6, 0.9, 0.6], at: [1.8, 0, -1.5], color: "#9a7048", tex: "planks" },
        { size: [0.5, 1.2, 0.5], at: [-2.5, 0, -2], color: "#8a9a8a" }
      ],
      stools: [{ x: 0.5, z: 0 }],
      marks: { bed: [0, -1.5], chair: [0.5, 0], door: [-3, -2.2], a: [-1.4, 1.2], b: [1.4, 1.2], center: [0, 2.2] },
      bounds: { x: [-14, 14], z: [-3.5, 7] }
    }
  },

  cast: {
    henry: { spec: "cast/henry.json", at: [0.5, 1], ry: 0 },
    scoville: { spec: "cast/scoville.json", at: [2, -1], ry: -60 },
    nurse: { spec: "nurse", at: [-1.5, -1], ry: 60 },
    mother: { spec: "cast/mother.json", at: [400, 0], ry: 0 }
  },

  voice: {
    file: "audio/clean.wav",
    words: "audio/clean.json",
    lines: [
      { who: null, text: "مخك بيمثل 2% بس من وزن جسمك.. بس هو اللي شايل كل ذكريات حياتك، وبيستهلك 20% من طاقة جسمك، كل ده بـ 20 وات بس، يعني أقل من أي لمبة عندك في البيت." },
      { who: null, text: "سنة 53، شاب أمريكي اسمه هنري مولايسون، عنده 27 سنة، كان بيعاني من صرع شديد ملوش علاج. الدكتور ويليام سكوفيل، جراح مخ في مستشفى هارتفورد، قرر يشيل الجزء المسبب للصرع، حتة صغيرة اسمها \"الحُصين\"." },
      { who: null, text: "العملية نجحت والصرع راح، بس حصلت الكارثة: هنري فقد قدرته على تكوين أي ذكرى جديدة! يتكلم معاك عادي، وبعد دقايق ينسى إنك كنت واقف قدامه، بيصحى كل يوم كأنه أول يوم في حياته." },
      { who: null, text: "ساعتها محدش كان يعرف إن الحُصين ده هو \"مخزن الذاكرة\"، الدكاترة دخلوا في منطقة مكنوش فاهمين وظيفتها أصلاً. هنري فضل عايش 55 سنة، بيشوف أهله وصحابه كأنهم غرباء لأول مرة، لحد ما مات سنة 2008.. ومن حالته دي، العالم كله فهم الذاكرة بتشتغل إزاي." }
    ]
  },

  acts: {
    henry: {
      walk: [
        { t0: "line:3.start+0.2", path: [[0.5, 1], [0.5, 1.6]], speed: 1.3, face: 0 },
        { t0: "line:4.word:28", path: [[0.5, 1.6], [0.5, 1]], speed: 1.3, face: 0 }
      ],
      face: [
        { t: 0, eyes: "open", mouth: "rest" },
        { t: "line:1.word:13", eyes: "arc", mouth: "smile" },
        { t: "line:2.word:14", eyes: "open", brow: "worried", mouth: "flat" },
        { t: "line:3.word:7", eyes: "wide", brow: "knit", mouth: "o" },
        { t: "line:4.word:28", eyes: "blank", brow: "off", mouth: "flat" },
        { t: "line:4.word:35", eyes: "sad", brow: "worried", mouth: "flat" }
      ],
      clips: [
        { clip: "hand_to_temple", at: "line:1.word:1", params: { side: "R" }, hold: 1.5, out: 6 },
        { clip: "hand_to_temple", at: "line:3.word:7", params: { side: "R" }, hold: 1.2, out: 6 },
        { clip: "lean_back", at: "line:4.word:28", params: {} }
      ],
      look: [
        { t: "line:2.word:18", at: [1.5, 1.8, 3] },
        { t: "line:3.word:8", at: [0, 1.8, 4] },
        { t: "line:4.word:24", at: [-0.5, 1.8, 4] }
      ]
    },
    scoville: {
      walk: [
        { t0: "line:2.start", path: [[-3, -2.2], [0, -1], [2, -1]], speed: 2.6, face: 0 }
      ],
      face: [
        { t: 0, eyes: "open", mouth: "rest" },
        { t: "line:2.word:18", eyes: "open", brow: "on", mouth: "rest" },
        { t: "line:2.word:34", eyes: "smug", mouth: "smirk" },
        { t: "line:3.word:7", eyes: "sad", brow: "worried", mouth: "flat" },
        { t: "line:4.word:6", eyes: "open", brow: "on", mouth: "rest" }
      ],
      clips: [
        { clip: "talk_hands", at: "line:2.word:18", params: { dur: 3.0, side: "R" } },
        { clip: "point", at: "line:2.word:34", params: { side: "R", dir: [0.35, 0.4, 0.3] }, hold: 1.2, out: 6 },
        { clip: "lean_back", at: "line:3.word:7", params: {} },
        { clip: "akimbo", at: "line:4.word:11", params: { side: "both" }, hold: 2.0, out: 6 }
      ],
      look: [
        { t: "line:2.word:6", at: [0.5, 1.8, 3] },
        { t: "line:3.word:8", at: [0.5, 1.8, 3] },
        { t: "line:4.word:24", at: [-1.5, 1.8, 4] }
      ]
    },
    nurse: {
      face: [
        { t: 0, eyes: "open", mouth: "rest" },
        { t: "line:2.word:18", eyes: "open", brow: "on", mouth: "smile" },
        { t: "line:3.word:7", eyes: "wide", brow: "worried", mouth: "o" },
        { t: "line:4.word:24", eyes: "sad", brow: "worried", mouth: "flat" }
      ],
      clips: [
        { clip: "shrug", at: "line:3.word:21", params: {}, hold: 1.0, out: 6 }
      ],
      look: [
        { t: "line:2.word:18", at: [2, 1.8, 2] },
        { t: "line:3.word:8", at: [0.5, 1.8, 3] },
        { t: "line:4.word:24", at: [-1.5, 1.8, 4] }
      ]
    },
    mother: {
      place: [{ t: "line:4.start", at: [-3, -2.2], ry: 45 }],
      walk: [
        { t0: "line:4.start+0.5", path: [[-3, -2.2], [-2, 0], [-1.2, 0.8]], speed: 1.3, face: 0 }
      ],
      face: [
        { t: "line:4.start", eyes: "open", mouth: "smile" },
        { t: "line:4.word:28", eyes: "sad", brow: "worried", mouth: "flat" },
        { t: "line:4.word:35", eyes: "sad", brow: "worried", mouth: "frown" }
      ],
      clips: [
        { clip: "wave", at: "line:4.word:24", params: { side: "R", eyes: "arc" }, hold: 1.0, out: 6 },
        { clip: "lean_over", at: "line:4.word:28", params: {} }
      ],
      look: [
        { t: "line:4.word:24", at: [0.5, 1.8, 4] }
      ]
    }
  },

  shots: [
    {
      t0: 0, t1: "line:1.end",
      camera: {
        move: "push",
        from: { pos: [0.6, 2.2, 8.5], target: [0.5, 1.7, 1], fov: 26 },
        to: { pos: [0.3, 2.1, 6.5], target: [0.5, 1.8, 1] },
        t0: 0, t1: "line:1.end"
      }
    },
    {
      t0: "line:2.start", t1: "line:2.end",
      camera: {
        move: "push",
        from: { pos: [1.5, 2.4, 11], target: [1, 1.7, -0.5], fov: 26 },
        to: { pos: [1.2, 2.3, 9], target: [1, 1.8, -0.5] },
        t0: "line:2.start", t1: "line:2.end"
      }
    },
    {
      t0: "line:3.start", t1: "line:3.end",
      camera: {
        move: "push",
        from: { pos: [0.6, 2.4, 9.5], target: [0.5, 1.8, 1], fov: 26 },
        to: { pos: [0.3, 2.2, 7.5], target: [0.5, 1.9, 1] },
        t0: "line:3.start", t1: "line:3.end"
      }
    },
    {
      t0: "line:4.start", t1: 49.6,
      camera: {
        move: "push",
        from: { pos: [0, 2.4, 13], target: [-0.3, 1.7, 0.9], fov: 26 },
        to: { pos: [0, 2.3, 11.5], target: [-0.3, 1.8, 0.9] },
        t0: "line:4.start", t1: 49.6
      }
    }
  ],

  captions: "words"
};
