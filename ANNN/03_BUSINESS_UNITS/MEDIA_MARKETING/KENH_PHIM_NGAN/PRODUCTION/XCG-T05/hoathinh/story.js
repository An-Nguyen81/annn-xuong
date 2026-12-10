// story.js — XCG-T05: Cuộc gọi "công an"
export const DUR = 360;
export const q = t => Math.floor(t * 12 + 1e-6) / 12;

export const VO = {
  L00: 10.0,
  L01: 40.0, L02: 45.0, L03: 50.0,
  L04: 90.0, L05: 95.0,
  L06: 150.0, L07: 155.0,
  L08: 180.0, L09: 184.0,
  L10: 220.0, L11: 225.0,
};
export const NO_BURN = new Set(['L00', 'L11']);

export const SHOTS = [
  [0, 20, 'h_wide'],
  [20, 38, 'title'],
  [38, 85, 'g_house'],
  [85, 140, 'boss_lair'],
  [140, 175, 'alley_meet'],
  [175, 210, 'ba4_stop'],
  [210, 245, 'slip'],
  [245, 280, 'police_arrive'],
  [280, 360, 'end'],
];
export function shotAt(t) { for (const s of SHOTS) if (t >= s[0] && t < s[1]) return s; return SHOTS[SHOTS.length - 1]; }
export const WIPES = [38, 85, 140, 280];

export const T = {
  logo: 22.0, epi: 26.0,
};

export const CUES = [
  [0, 'hook', 70], [20, 'theme', 132], [38, 'sitcom', 112], [140, 'sneaky', 96],
  [210, 'resolve', 120], [280, 'outro', 132],
];
export const AMB = [[0, 360, 'street']];
