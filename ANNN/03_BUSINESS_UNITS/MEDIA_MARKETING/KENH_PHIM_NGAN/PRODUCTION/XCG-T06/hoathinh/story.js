// story.js — XCG-T06: Con đang ở đâu?
export const DUR = 360;
export const q = t => Math.floor(t * 12 + 1e-6) / 12;

export const VO = {
  L00: 5.0,
  L01: 12.0, L02: 17.0,
  L03: 90.0, L04: 110.0,
  L05: 160.0, L06: 180.0,
  L07: 240.0, L08: 270.0,
  L09: 295.0,
  L10: 330.0,
  L11: 360.0,
};
export const NO_BURN = new Set(['L00', 'L11']);

export const SHOTS = [
  [0, 20, 'h_wide'],
  [20, 38, 'title'],
  [38, 90, 'g_house'],
  [90, 150, 'boss_lair'],
  [150, 220, 'alley_meet'],
  [220, 280, 'ba4_stop'],
  [280, 320, 'slip'],
  [320, 350, 'police_arrive'],
  [350, 360, 'end'],
];
export function shotAt(t) { for (const s of SHOTS) if (t >= s[0] && t < s[1]) return s; return SHOTS[SHOTS.length - 1]; }
export const WIPES = [38, 90, 150, 320];

export const T = {
  logo: 22.0, epi: 26.0,
};

export const CUES = [
  [0, 'hook', 70], [20, 'theme', 132], [38, 'sitcom', 112], [150, 'sneaky', 96],
  [220, 'resolve', 120], [320, 'outro', 132],
];
export const AMB = [[0, 360, 'street']];
