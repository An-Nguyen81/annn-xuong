// story.js — một timeline duy nhất: thoại, cú máy, chuyển cảnh, nhạc, thẻ chữ. Đơn vị: giây phim.
export const DUR = 371;
export const q = t => Math.floor(t * 12 + 1e-6) / 12;   // nhân vật chạy "on twos" (12 fps)

// thời điểm bắt đầu từng câu thoại (id trong lines_vi.json)
export const VO = {
  L00: 13.2,
  L01: 44.0, L02: 50.6, L03: 54.6, L04: 59.6, L05: 64.2, L06: 69.4,
  L07: 97.0, L08: 105.4, L09: 108.6, L10: 111.6,
  L11: 121.0,
  L12: 160.5,
  L13: 178.0, L14: 186.4, L15: 189.6, L16: 192.4, L17: 195.4, L18: 199.6,
  L19: 212.6, L20: 221.2, L21: 224.6, L22: 228.4,
  L23: 240.4, L24: 245.0, L25: 249.0, L26: 263.0, L27: 271.0, L28: 272.8,
  L29: 286.0, L30: 293.6, L31: 296.2,
  L32: 299.5, L33: 302.8, L34: 304.2, L35: 306.8, L35b: 306.8, L36: 308.0,
  L37: 322.0, L38: 339.0, L39: 353.2,
};
// các câu chỉ đọc trên thẻ chữ (chữ đã có trên hình) — vẫn có trong .srt
export const NO_BURN = new Set(['L00', 'L37', 'L38', 'L39']);

// cú máy: [t0, t1, tên]
export const SHOTS = [
  [0, 4.2, 'h_wide'], [4.2, 8.5, 'h_hand'], [8.5, 12, 'h_push'], [12, 20, 'h_freeze'],
  [20, 38, 'title'],
  [38, 43.6, 'k_wide'], [43.6, 50.4, 'k_two'], [50.4, 54.4, 'k_nu'], [54.4, 59.2, 'k_two'], [59.2, 63.8, 'k_whisper'],
  [63.8, 68.2, 'k_dad'], [68.2, 68.7, 'k_whip'], [68.7, 72.6, 'k_mom'], [72.6, 74.6, 'k_wide2'],
  [74.6, 90, 'alley'],
  [90, 96.8, 'v_wide'], [96.8, 104.9, 'v_two'], [104.9, 107.0, 'v_bg'], [107.0, 111.4, 'v_hm'], [111.4, 114.5, 'v_two2'], [114.5, 119.5, 'v_peel'],
  [119.5, 133, 'b4_cu'], [133, 150, 'timelapse'],
  [150, 153.5, 'bell'], [153.5, 160.3, 'gate_out'], [160.3, 166.5, 'inter'], [166.5, 169.5, 'watch'], [169.5, 171.5, 'inter2'],
  [171.5, 186.2, 'g_approach'], [186.2, 188.0, 'g_nu'], [188.0, 192.2, 'g_hm'], [192.2, 195.0, 'g_nu'], [195.0, 199.4, 'g_whip'],
  [199.4, 201.8, 'g_gadget'], [201.8, 204.0, 'g_nu3'], [204.0, 212.4, 'g_sign'],
  [212.4, 216.0, 'r_shout'], [216.0, 220.8, 'r_run'], [220.8, 232.2, 'r_yard'], [232.2, 240.0, 'r_check'],
  [240.0, 244.6, 'c_panic'], [244.6, 248.4, 'c_bike'], [248.4, 255.4, 'c_slip'], [255.4, 262.6, 'c_lu'], [262.6, 270.4, 'c_b4'], [270.4, 280.0, 'c_hold'],
  [280.0, 285.6, 'p_arrive'], [285.6, 293.4, 'p_speech'], [293.4, 298.0, 'p_led'], [298.0, 302.4, 'd_arrive'], [302.4, 311.8, 'd_two'], [311.8, 320.0, 'home'],
  [320.0, 338.4, 'card1'], [338.4, 352.4, 'card2'], [352.4, 363.0, 'card3'], [363.0, 371, 'end'],
];
export function shotAt(t) { for (const s of SHOTS) if (t >= s[0] && t < s[1]) return s; return SHOTS[SHOTS.length - 1]; }
// chuyển cảnh xoáy (màu mật khẩu) tại các mốc cắt giữa hai "thế giới"
export const WIPES = [38, 90, 150, 320];

// các mốc hành động (dùng chung cho hình và âm)
export const T = {
  logo: 24.0, epi: 28.0, luBark: 27.0,
  whisperGlow: [60.0, 63.6], gulpDad: 73.2,
  peelToss: 114.8, peelLand: 116.2, clap: 112.8,
  bell: 150.2, gateOpen: 153.8, horn: [159.8, 161.6, 163.0, 170.0],
  hmStop: 174.0, gadgetOut: 197.6, beep: [198.4, 198.7, 199.0, 199.6, 199.8, 200.0],
  shake1: [213.0, 213.6], shake2: [214.6, 215.2],
  kick: [245.0, 245.7, 246.4, 247.1, 247.8], slipStep: 249.6, slipLand: 251.8,
  luIn: 255.6, luBite: 258.0, sandalOff: 260.0, cartStop: 264.0, broomUp: 264.6,
  siren: 279.0, policeStop: 283.2, sai: 306.8, whisper2: [309.8, 311.6],
  gau: 364.0,
};

// nhạc: [t0, tên cue, bpm]
export const CUES = [
  [0, 'hook', 70], [12, 'silence', 0], [20, 'theme', 132], [38, 'sitcom', 112], [74.6, 'walk', 112], [90, 'sneaky', 96], [133, 'lapse', 96],
  [150, 'tense', 88], [187.5, 'silence', 0], [189.6, 'tense2', 88], [201.8, 'silence', 0], [204.0, 'alarm', 120], [212.4, 'resolve', 120],
  [240.0, 'clown', 150], [280.0, 'warm', 100], [305.4, 'silence', 0], [306.8, 'warm2', 100], [320.0, 'lesson', 96], [363.0, 'outro', 132],
];
// môi trường âm (ambience) theo cú máy
export const AMB = [[0, 20, 'crowd'], [20, 38, 'none'], [38, 74.6, 'kitchen'], [74.6, 90, 'alley'], [90, 150, 'noon'], [150, 160.3, 'kids'], [160.3, 171.5, 'traffic'], [171.5, 220.8, 'street'], [220.8, 240, 'yard'], [240, 311.8, 'crowd'], [311.8, 320, 'alley'], [320, 371, 'none']];
