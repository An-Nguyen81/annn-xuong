// story.js — XCG-T07: Bạn mới trong game
export const DUR = 360;
export const q = t => Math.floor(t * 12 + 1e-6) / 12;

export const VO = {
  L00: 5.0,
  L01: 15.0, L02: 27.0,
  L03: 45.0, L04: 65.0,
  L05: 100.0, L06: 125.0,
  L07: 160.0, L08: 185.0,
  L09: 220.0, L10: 250.0,
  L11: 290.0, L12: 320.0,
  L13: 350.0,
  L14: 360.0,
};
export const NO_BURN = new Set(['L00', 'L14']);

export const SHOTS = [
  [0, 20, 'h_wide'],
  [20, 35, 'title'],
  [35, 90, 'g_house'],
  [90, 150, 'boss_lair'],
  [150, 240, 'alley_meet'],
  [240, 280, 'ba4_stop'],
  [280, 320, 'slip'],
  [320, 350, 'police_arrive'],
  [350, 360, 'end'],
];
export function shotAt(t) { for (const s of SHOTS) if (t >= s[0] && t < s[1]) return s; return SHOTS[SHOTS.length - 1]; }
export const WIPES = [35, 90, 150, 240, 320];

export const T = {
  logo: 20.0, epi: 24.0,
};

export const CUES = [
  [0, 'hook', 70], [20, 'theme', 132], [35, 'sitcom', 112], [150, 'sneaky', 96],
  [240, 'resolve', 120], [320, 'outro', 132],
];
export const AMB = [[0, 360, 'street']];
