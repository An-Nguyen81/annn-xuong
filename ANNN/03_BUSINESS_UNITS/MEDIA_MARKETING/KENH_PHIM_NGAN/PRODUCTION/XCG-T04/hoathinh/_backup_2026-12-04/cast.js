// cast.js — dàn nhân vật Xóm Cảnh Giác (rig 2.5D dùng chung). Gốc toạ độ ở chân, y âm là lên trên; face=1 nhìn sang phải (3/4), -1 lật gương.
import { clamp, lerp, hash, TAU } from '/core/lib.js';
import { INK, push, pop, translate, rotate, scale, shape, fillOnly, stroke, ell, arc, spline, rr, rect, noodle, quad, dot, text } from './toon.js';

export const WHITE = '#ffffff';
const MOUTH_IN = '#4a1a2a', TONGUE = '#e8637a';
const SKIN = { a: '#f6cfa6', as: '#dba57c', b: '#e9b98c', bs: '#c98f62', c: '#d9a274', cs: '#b07a4e', d: '#f2d2b3', ds: '#d2a888' };

// —— thông số từng nhân vật ——
export const C = {
  NU: { leg: 92, torso: 90, neck: 10, hr: 70, tw: 44, legW: 22, armW: 17, arm: 92, skin: SKIN.a, skinS: SKIN.as, top: { t: 'tee', c: '#fbfbf7', s: '#d9dcea' }, bot: { t: 'skirt', c: '#2f7fd8', s: '#2160a8' }, sock: '#ffffff', shoe: '#2b2440', hair: { t: 'pigtails', c: '#2a1d24', tie: '#ff5fa2' }, cheek: '#ff9fb4', bag: '#ff7fb6', bagS: '#e0569a', eyeK: 1.12 },
  MOM: { leg: 168, torso: 160, neck: 22, hr: 74, tw: 56, legW: 28, armW: 22, arm: 158, skin: SKIN.d, skinS: SKIN.ds, top: { t: 'long', c: '#ff9a52', s: '#e2753a' }, bot: { t: 'pants', c: '#3a3f6b', s: '#2a2e52' }, shoe: '#7a3b2a', hair: { t: 'pony', c: '#2a1a1e' }, cheek: '#ffaaa0' },
  DAD: { leg: 165, torso: 168, neck: 18, hr: 80, tw: 66, belly: 16, legW: 32, armW: 25, arm: 160, skin: SKIN.b, skinS: SKIN.bs, top: { t: 'tee', c: '#3d8bff', s: '#2a6ad0', collar: 1 }, bot: { t: 'pants', c: '#c9b07a', s: '#a68d58' }, shoe: '#4a3a2a', hair: { t: 'short', c: '#22181c' } },
  HM: { leg: 140, torso: 175, neck: 8, hr: 84, tw: 92, belly: 52, legW: 42, armW: 30, arm: 150, skin: SKIN.c, skinS: SKIN.cs, top: { t: 'tee', c: '#ff8a2a', s: '#e0661a', flowers: 1, collar: 1 }, bot: { t: 'pants', c: '#5a4a3a', s: '#43362a' }, shoe: '#e8d24a', sandal: 1, hair: { t: 'none', c: '#22181c' }, hat: 'cap', capC: '#e8322a', capS: '#b8221c', shades: 1, glove: '#f4f1ea', stubble: 1 },
  BG: { leg: 186, torso: 168, neck: 36, hr: 66, tw: 38, legW: 19, armW: 16, arm: 165, skin: SKIN.b, skinS: SKIN.bs, top: { t: 'tee', c: '#4cc45e', s: '#34994a' }, bot: { t: 'pants', c: '#4a6fa8', s: '#36578a' }, shoe: '#d8d2c4', hair: { t: 'messy', c: '#2a2026' }, bigEars: 1, shades: 1 },
  B4: { leg: 150, torso: 150, neck: 14, hr: 72, tw: 56, belly: 8, legW: 30, armW: 22, arm: 150, skin: SKIN.c, skinS: SKIN.cs, top: { t: 'baba', c: '#8e4fc9', s: '#6c3aa0' }, bot: { t: 'pants', c: '#2a2433', s: '#1c1824' }, shoe: '#5a4636', sandal: 1, hair: { t: 'bun', c: '#b9b4bd' }, hat: 'nonla', wrinkles: 1, cheek: '#e9a08a' },
  TEA: { leg: 172, torso: 158, neck: 22, hr: 72, tw: 50, legW: 26, armW: 20, arm: 156, skin: SKIN.d, skinS: SKIN.ds, top: { t: 'aodai', c: '#e8434f', s: '#bd2c39' }, bot: { t: 'pants', c: '#fbfbf7', s: '#dcdce6' }, shoe: '#2b2440', hair: { t: 'long', c: '#1e1418' }, cheek: '#ffaaa0' },
  GUA: { leg: 168, torso: 168, neck: 20, hr: 76, tw: 62, belly: 10, legW: 30, armW: 24, arm: 158, skin: SKIN.b, skinS: SKIN.bs, top: { t: 'long', c: '#9aa05a', s: '#787e40', collar: 1, pocket: 1 }, bot: { t: 'pants', c: '#6e7440', s: '#565a30' }, shoe: '#2b2440', hair: { t: 'short', c: '#22181c' }, hat: 'guard', mustache: 1 },
  QTD: { leg: 178, torso: 172, neck: 20, hr: 76, tw: 66, legW: 31, armW: 25, arm: 162, skin: SKIN.b, skinS: SKIN.bs, top: { t: 'uniform', c: '#3f8a52', s: '#2e6a3e' }, bot: { t: 'pants', c: '#3f8a52', s: '#2e6a3e' }, shoe: '#1e1a24', hair: { t: 'short', c: '#22181c' }, hat: 'police' },
  PAR: { leg: 165, torso: 162, neck: 18, hr: 74, tw: 62, legW: 30, armW: 24, arm: 158, skin: SKIN.b, skinS: SKIN.bs, top: { t: 'tee', c: '#9aa3b5', s: '#7b8498' }, bot: { t: 'pants', c: '#4a4a5a', s: '#383846' }, shoe: '#2b2440', hair: { t: 'short', c: '#2a2026' } },
  XO1: { leg: 165, torso: 165, neck: 18, hr: 74, tw: 62, legW: 30, armW: 24, arm: 158, skin: SKIN.c, skinS: SKIN.cs, top: { t: 'tee', c: '#f2c230', s: '#cf9e18' }, bot: { t: 'pants', c: '#3a5a8a', s: '#2a4470' }, shoe: '#2b2440', hair: { t: 'short', c: '#2a2026' }, hat: 'helmet', helmC: '#ff6a3d' },
  XO2: { leg: 168, torso: 160, neck: 18, hr: 74, tw: 58, legW: 30, armW: 24, arm: 158, skin: SKIN.b, skinS: SKIN.bs, top: { t: 'tee', c: '#5ac8c8', s: '#3a9e9e' }, bot: { t: 'pants', c: '#5a4a3a', s: '#43362a' }, shoe: '#2b2440', hair: { t: 'short', c: '#2a2026' }, hat: 'helmet', helmC: '#3d6bd8' },
};
// tên + màu thẻ phụ đề
export const WHO = {
  NU: ['Bé Nu', '#ff5fa2'], MOM: ['Mẹ', '#ff8a3a'], DAD: ['Ba', '#3d7bff'], HM: ['Hai Mập', '#ff4a2a'], BG: ['Ba Gầy', '#2fae4e'],
  B4: ['Bà 4', '#9a4fd8'], TEA: ['Cô Lan', '#e8434f'], GUA: ['Chú bảo vệ', '#7a8a2a'], QTD: ['Quân Triều Đình', '#2e7d4f'], PAR: ['Phụ huynh', '#7b8498'],
  NAR: ['Dẫn truyện', '#e0a800'], CHORUS: ['Cô Lan & Bà 4', '#c2439a'],
};

// —— các mảnh khuôn mặt ——
export function eye(cx, cy, rx, ry, { lid = 0, look = [0, 0], pupil = 4.5, skin = SKIN.a, closed = false, lw = 6, jitter = 0, lower = 0, happy = false } = {}) {
  if (closed || happy) { stroke(arc(cx, cy + ry * (happy ? .3 : .15), rx * .8, ry * .45, happy ? Math.PI * 1.1 : Math.PI * .1, happy ? Math.PI * 1.9 : Math.PI * .9, 14), lw); return; }
  shape(ell(cx, cy, rx, ry, 32), {
    fill: WHITE, lw, shade: () => {
      dot(cx + look[0] * rx * .55 + jitter, cy + look[1] * ry * .5, pupil);
      if (lid > 0) { const yl = cy - ry + lid * 2 * ry; fillOnly([[cx - rx * 1.4, cy - ry * 1.5], [cx + rx * 1.4, cy - ry * 1.5], [cx + rx * 1.4, yl], [cx - rx * 1.4, yl + ry * .08]], skin, { boil: .5 }); stroke([[cx - rx * 1.2, yl + ry * .08], [cx + rx * 1.2, yl]], lw); }
      if (lower > 0) { const yb = cy + ry - lower * 2 * ry; fillOnly([[cx - rx * 1.4, yb], [cx + rx * 1.4, yb], [cx + rx * 1.4, cy + ry * 1.5], [cx - rx * 1.4, cy + ry * 1.5]], skin, { boil: .5 }); stroke([[cx - rx * 1.2, yb], [cx + rx * 1.2, yb]], lw * .8); }
    }
  });
}
export function mouth(cx, cy, mw, { o = 0, w = 1, sm = 0, skew = 0, lw = 6, teeth = true } = {}) {
  const hw = mw * w / 2, k = mw * .22, lc = [cx - hw, cy - sm * k + skew * k], rc = [cx + hw, cy - sm * k - skew * k];
  if (o < .07) { stroke(quad(lc, [cx, cy + sm * k * 1.2], rc, 12), lw); return; }
  const h = o * mw * .62;
  const P = [...quad(lc, [cx, cy - h * .25 + sm * k * .4], rc, 12), ...quad(rc, [cx, cy + h + sm * k * .6], lc, 14)];
  shape(P, { fill: MOUTH_IN, lw, shade: () => {
    if (teeth && o > .22) fillOnly(rect(cx - hw * 1.2, cy - h, hw * 2.4, h * .3 + 6), WHITE, { boil: .3 });
    fillOnly(ell(cx + hw * .15, cy + h * .95, hw * .6, h * .45, 18), TONGUE, { boil: .3 });
  } });
}
export function hand(x, y, ang, r = 20, col = SKIN.a, { fist = false, lw = 6 } = {}) {
  push(); translate(x, y); rotate(ang);
  const pts = fist ? spline([[-r * .6, -r * .8], [r * .7, -r * .9], [r * 1.1, -r * .1], [r * .8, r * .8], [-r * .5, r * .9], [-r * .9, 0]])
    : spline([[-r * .5, -r * .85], [r * .5, -r * 1.05], [r * 1.35, -r * .75], [r * 1.05, -r * .3], [r * 1.5, -r * .1], [r * 1.1, r * .3], [r * 1.35, r * .7], [r * .6, r * .95], [-r * .6, r * .8], [-r * .95, 0]]);
  shape(pts, { fill: col, lw });
  pop();
}
export const sweat = (x, y, s = 1) => shape(spline([[x, y - 16 * s], [x + 9 * s, y + 4 * s], [x, y + 12 * s], [x - 9 * s, y + 4 * s]]), { fill: '#bfe9ff', lw: 5 });

// —— đạo cụ cầm tay (toạ độ tại bàn tay) ——
export function prop(name, x, y, a, o = {}) {
  push(); translate(x, y); rotate(a);
  if (name === 'broom') {   // chổi đót: cán dài + bó đót
    rotate(o.ra ?? -1.4);
    shape(rr(-150, -7, 300, 14, 6), { fill: '#c58a4a', lw: 5 });
    shape(spline([[140, -10], [150, -26], [260, -70], [300, -40], [310, 0], [300, 40], [260, 70], [150, 26], [140, 10]]), { fill: '#e6c873', lw: 6, shade: () => { for (let k = -3; k <= 3; k++) stroke([[160, k * 4], [300, k * 18]], 3, { line: '#b8963e' }); } });
    shape(rr(132, -18, 22, 36, 5), { fill: '#d43a3a', lw: 5 });
  } else if (name === 'phone') {
    shape(rr(-14, -48, 30, 54, 6), { fill: '#2b2440', lw: 5, shade: () => fillOnly(rr(-10, -44, 22, 42, 3), o.glow ? '#bfe9ff' : '#5a6a8a', { boil: .2 }) });
  } else if (name === 'radio') {   // bộ đàm
    stroke([[6, -60], [6, -95]], 6); shape(rr(-16, -64, 34, 70, 7), { fill: '#2e2a36', lw: 5, shade: () => { fillOnly(rr(-10, -56, 22, 16, 3), '#9be37a', { boil: .2 }); for (let k = 0; k < 3; k++) stroke([[-8, -30 + k * 9], [12, -30 + k * 9]], 3, { line: '#6a6276' }); } });
    if (o.led) dot(10, -100, 7, '#ff4a3a');
  } else if (name === 'banana') {
    shape(spline([[-6, 0], [30, -40], [60, -50], [66, -40], [34, -24], [4, 12]]), { fill: '#ffd93a', lw: 5, shade: () => fillOnly(spline([[0, 8], [36, -26], [70, -40], [70, -30], [10, 16]]), '#e2b51e', { boil: .3 }) });
  } else if (name === 'gadget') { gadget(0, -30, 1, o); }
  else if (name === 'chopsticks') { stroke([[0, 0], [70, -40]], 5, { line: '#a06a3a' }); stroke([[0, 6], [72, -30]], 5, { line: '#a06a3a' }); }
  else if (name === 'cloth') { shape(spline([[-10, -10], [40, -20], [60, 10], [10, 24]]), { fill: '#5a4a3a', lw: 5 }); }
  pop();
}
// MÁY ĐOÁN MẬT KHẨU 3000 — đồ công nghệ đồng nát của bọn gian
export function gadget(x, y, s = 1, { screen = '', beep = 0, t = 0 } = {}) {
  push(); translate(x, y); scale(s);
  stroke(spline([[30, -60], [44, -100], [26, -130], [46, -170]], false), 5);   // ăng-ten cong
  for (let k = 0; k < 5; k++) stroke(arc(36, -100 - k * 12, 12, 5, 0, Math.PI * 2, 10), 3);   // lò xo
  dot(46, -172, 9, beep ? '#ff3a3a' : '#7a2a2a');
  shape(rr(-70, -62, 140, 110, 14), { fill: '#9aa2ad', lw: 6, shade: () => { fillOnly(rect(30, -70, 60, 130), '#7a828e', { boil: .3 }); fillOnly(rr(-56, -50, 112, 46, 6), '#1e2a1e', { boil: .2 }); } });
  if (screen) text(screen, 0, -26, { font: '400 44px VT323', fill: '#9be37a' });
  shape(rr(-64, 4, 128, 40, 4), { fill: '#f3e27a', lw: 4 });   // nhãn băng keo
  text('MÁY ĐOÁN', 0, 15, { font: '800 13px "Baloo 2"', fill: INK }); text('MẬT KHẨU 3000', 0, 32, { font: '800 13px "Baloo 2"', fill: INK });
  shape(rr(-80, -20, 14, 30, 4), { fill: '#d0d0d0', lw: 4 });   // băng keo vá
  pop();
}

// —— rig người ——
// P: {c (mã), x, y, s, face, sq, lean, bob, t, look, lid, lower, brow, blink, happy, mouth:{o,w,sm,skew}, armR:{h,bend,fist}, armL, holdR, holdL,
//     legL, legR, sit, headTilt, sweat, nerv, shades (0 đeo kính .. 1 tụt xuống mũi), hairSwing, pupil, eyeK, noBag, propO}
export function person(P) {
  const c = C[P.c], f = P.face ?? 1, ner = P.nerv ?? 0;
  const jit = ner ? (hash(Math.floor((P.t || 0) * 12) * 3.3 + c.hr) - .5) * 7 * ner : 0;
  push(); translate(P.x + jit, P.y + (P.bob || 0)); scale((P.s ?? 1) * f, (P.s ?? 1) * (P.sq ?? 1));
  const L = c.leg, T = c.torso, tw = c.tw, be = c.belly || 0;
  // chân
  const legs = [[-1, P.legL || [0, 0]], [1, P.legR || [0, 0]]];
  for (const [sx, lg] of legs) drawLeg(c, P, sx, lg);
  push(); translate(0, -L); rotate(P.lean ?? 0);
  // tóc dài / đuôi ngựa / cặp sau lưng
  const hy = -T - c.neck - c.hr * .82;
  if (c.hair.t === 'long') { push(); translate(0, hy); rotate(P.headTilt ?? 0); shape(spline([[-c.hr * .9, -c.hr * .3], [-c.hr * .2, -c.hr * .9], [c.hr * .3, -c.hr * .4], [c.hr * .1, c.hr * 1.4], [-c.hr * .5, c.hr * 3.0], [-c.hr * 1.1, c.hr * 2.6], [-c.hr * 1.05, c.hr * .8]]), { fill: c.hair.c, lw: 7 }); pop(); }
  if (c.bag && !P.noBag) shape(rr(-tw - 52, -T + 8, 62, 92, 18), { fill: c.bag, lw: 6, shade: () => fillOnly(rect(-tw - 60, -T + 70, 80, 40), c.bagS, { boil: .3 }) });
  const shF = [tw * .72, -T + 16], shB = [-tw * .72, -T + 16];
  drawArm(c, P, shB, P.armL || { h: [-10, c.arm], bend: -14 }, P.holdL, -1);
  // áo dài: tà sau
  if (c.top.t === 'aodai') { const sw = Math.sin((P.t || 0) * 3) * 6; shape(spline([[-tw * .85, -6], [-tw * .25, -4], [-tw * .55 + sw, L * .58], [-tw * 1.25 + sw, L * .55]]), { fill: c.top.s, lw: 6 }); }
  // váy
  if (c.bot.t === 'skirt') shape([[-tw * .95, -8], [tw * .95, -8], [tw * 1.45, L * .42], [-tw * 1.45, L * .42]], { fill: c.bot.c, lw: 6, shade: () => { fillOnly(rect(tw * .5, -20, 200, 200), c.bot.s, { boil: .3 }); for (const k of [-.6, 0, .6]) stroke([[tw * k, -2], [tw * k * 1.35, L * .4]], 4, { line: c.bot.s }); } });
  if (c.bot.t === 'shorts' || c.bot.t === 'pants') shape(spline([[-tw * .9, -12], [tw * .9, -12], [tw * .85, 26], [-tw * .85, 26]]), { fill: c.bot.c, lw: 6 });
  // thân
  const body = spline([[-tw * .9, -T], [0, -T - 8], [tw * .9, -T], [tw + be * .7, -T * .55], [tw * .85 + be, -T * .22], [tw * .82, 4], [-tw * .82, 4], [-tw * .95 - be * .4, -T * .32], [-tw, -T * .7]]);
  shape(body, { fill: c.top.c, lw: 7, shade: () => {
    fillOnly(spline([[-tw * 1.4, -T - 20], [-tw * .45, -T * .7], [-tw * .55, -T * .2], [-tw * .4, 20], [-tw * 1.6, 20]]), c.top.s, { boil: .4 });
    if (c.top.flowers) for (let i = 0; i < 9; i++) { const fx = -tw * .8 + hash(i * 3.7) * tw * 1.9, fy = -T * .9 + hash(i * 9.1) * T * .85; flower(fx, fy, 13); }
    if (c.top.t === 'baba') { for (let k = 0; k < 4; k++) dot(tw * .25, -T * .8 + k * T * .2, 4.5, '#f0e0ff'); stroke([[tw * .25 - 2, -T + 4], [tw * .2, 0]], 3, { line: c.top.s }); }
    if (c.top.t === 'uniform') { fillOnly(rect(-tw * 1.2, -T * .18, tw * 2.6, 20), '#2a2a2a', { boil: .2 }); fillOnly(rr(tw * .05, -T * .2, 24, 24, 4), '#e8c84a', { boil: .2 }); for (const sx of [-.45, .45]) fillOnly(rr(tw * sx - 16, -T * .78, 34, 30, 4), c.top.s, { boil: .2 }); }
    if (c.top.pocket) fillOnly(rr(tw * .1, -T * .78, 34, 34, 4), c.top.s, { boil: .2 });
  } });
  if (c.top.t === 'aodai') {   // tà trước + cổ cao
    const sw = Math.sin((P.t || 0) * 3 + 1) * 6;
    shape(spline([[-tw * .2, -4], [tw * .85, -6], [tw * 1.1 + sw, L * .56], [tw * .25 + sw, L * .6]]), { fill: c.top.c, lw: 6 });
    stroke(spline([[tw * .05, -T - 4], [tw * .5, -T * .82], [tw * .78, -T * .7]], false), 4);
  }
  if (c.top.collar || c.top.t === 'uniform') { shape([[-tw * .5, -T - 6], [-4, -T + 22], [-tw * .2, -T + 36], [-tw * .62, -T + 10]], { fill: c.top.t === 'uniform' ? '#d8322a' : c.top.s, lw: 5 }); shape([[tw * .5, -T - 6], [4, -T + 22], [tw * .2, -T + 36], [tw * .62, -T + 10]], { fill: c.top.t === 'uniform' ? '#d8322a' : c.top.s, lw: 5 }); }
  if (c.bag && !P.noBag) stroke([[tw * .15, -T - 2], [tw * .35, -T * .3]], 7, { line: c.bagS });   // quai cặp
  // cổ + đầu
  shape(noodle([0, -T + 6], [4, -T - c.neck - 10], 0, c.hr * .42, c.hr * .42), { fill: c.skin, lw: 6 });
  push(); translate(4, hy); rotate(P.headTilt ?? 0); head(c, P); pop();
  drawArm(c, P, shF, P.armR || { h: [10, c.arm], bend: 14 }, P.holdR, 1);
  pop();
  if (P.sweat != null && P.sweat !== false) { const u = (P.sweat || 0) % 1, top = -L - T - c.neck - c.hr * 1.4; sweat(-c.hr * .9, top + u * 50, 1.1); sweat(c.hr * 1.2, top + 20 + ((u + .5) % 1) * 50, .9); }
  pop();
}
function flower(x, y, r) {
  for (let k = 0; k < 5; k++) { const a = k / 5 * TAU; fillOnly(ell(x + Math.cos(a) * r * .7, y + Math.sin(a) * r * .7, r * .5, r * .5, 10), '#fff1a8', { boil: .2 }); }
  fillOnly(ell(x, y, r * .35, r * .35, 8), '#d8322a', { boil: .2 });
}
function drawLeg(c, P, sx, lg) {
  const L = c.leg, tw = c.tw, hip = [sx * tw * .45, -L];
  const skinLeg = c.bot.t === 'skirt', pantsCol = skinLeg ? c.skin : c.bot.c;
  if (P.sit) {   // ngồi xe: đùi ngang, cẳng chân thẳng xuống
    const knee = [hip[0] + L * .55 + lg[0] * .3, -L + 10 + lg[1] * .2], ank = [knee[0] + 10 + lg[0], knee[1] + L * .5 + lg[1]];
    shape(noodle(hip, knee, 0, c.legW, c.legW), { fill: pantsCol, lw: 6 });
    shape(noodle(knee, ank, 0, c.legW, c.legW * .9), { fill: c.bot.t === 'shorts' || skinLeg ? c.skin : pantsCol, lw: 6 });
    foot(c, ank); return;
  }
  const ank = [sx * tw * .5 + lg[0], -14 + lg[1]];
  shape(noodle(hip, ank, sx * -4, c.legW, c.legW * .9), { fill: pantsCol, lw: 6, shade: () => {
    if (c.bot.t === 'shorts') fillOnly(rect(-300, -L * .5 + lg[1] * .5, 600, L), c.skin, { boil: .3 });
    if (c.sock) fillOnly(rect(-300, -38 + lg[1], 600, 60), c.sock, { boil: .3 });
  } });
  foot(c, ank);
}
function foot(c, a) {
  if (c.sandal) { shape(spline([[a[0] - 22, a[1] + 14], [a[0] + 44, a[1] + 10], [a[0] + 46, a[1] + 18], [a[0] - 24, a[1] + 20]]), { fill: c.shoe, lw: 5 }); shape(spline([[a[0] - 16, a[1] + 12], [a[0] - 14, a[1] - 6], [a[0] + 14, a[1] - 6], [a[0] + 40, a[1] + 6], [a[0] + 36, a[1] + 13]]), { fill: c.skin, lw: 5 }); return; }
  shape(spline([[a[0] - 22, a[1] + 16], [a[0] - 18, a[1] - 6], [a[0] + 10, a[1] - 8], [a[0] + 40, a[1] + 6], [a[0] + 38, a[1] + 18]]), { fill: c.shoe, lw: 6 });
}
function drawArm(c, P, sh, arm, holding, side) {
  const hp = [sh[0] + arm.h[0], sh[1] + arm.h[1]], ang = Math.atan2(hp[1] - sh[1], hp[0] - sh[0]);
  const longSl = c.top.t !== 'tee';
  shape(noodle(sh, hp, arm.bend ?? 0, c.armW, c.armW * .85), { fill: longSl ? c.top.c : c.skin, lw: 6 });
  if (!longSl) { const el = [sh[0] + arm.h[0] * .38, sh[1] + arm.h[1] * .38]; shape(noodle(sh, el, (arm.bend ?? 0) * .3, c.armW + 12, c.armW + 10), { fill: c.top.c, lw: 6 }); }
  const hc = c.glove || c.skin;
  if (holding && holding !== 'none') {
    const back = holding === 'broom' || holding === 'gadget';
    if (back) prop(holding, hp[0], hp[1], 0, P.propO || {});
    hand(hp[0], hp[1], ang, c.armW * .9, hc, { fist: true });
    if (!back) prop(holding, hp[0] + 6, hp[1] - 4, -(P.lean || 0), P.propO || {});
    return;
  }
  hand(hp[0], hp[1], ang, c.armW * .9, hc, { fist: !!arm.fist });
}
function head(c, P) {
  const r = c.hr, K = c.eyeK || 1, ner = P.nerv ?? 0;
  // tóc sau đầu / búi / bím
  if (c.hair.t === 'pigtails') { const sw = P.hairSwing || 0; for (const [x, y, k] of [[-r * 1.02, r * .05, -1], [r * .9, -r * .05, 1]]) { push(); translate(x, y); rotate(k * .35 + sw); shape(spline([[0, -14], [k * 46, -26], [k * 62, 10], [k * 40, 40], [0, 16]]), { fill: c.hair.c, lw: 6 }); shape(ell(0, 0, 12, 14, 12), { fill: c.hair.tie, lw: 5 }); pop(); } }
  if (c.hair.t === 'pony') { const sw = P.hairSwing || 0; push(); translate(-r * .8, -r * .45); rotate(.4 + sw); shape(spline([[0, -18], [-40, -10], [-70, 40], [-60, 110], [-30, 80], [-10, 30], [10, 10]]), { fill: c.hair.c, lw: 6 }); pop(); }
  if (c.bigEars) shape(ell(r * .98, r * .02, r * .26, r * .36, 18), { fill: c.skin, lw: 6, shade: () => fillOnly(ell(r * 1.0, r * .05, r * .12, r * .22, 12), c.skinS, { boil: .3 }) });
  // tai sau
  const er = c.bigEars ? [r * .42, r * .55] : [r * .17, r * .24];
  shape(ell(c.bigEars ? -r * .86 : -r * .72, r * .06, er[0], er[1], 18), { fill: c.skin, lw: 6, shade: () => fillOnly(ell(-r * .7, r * .08, er[0] * .5, er[1] * .6, 12), c.skinS, { boil: .3 }) });
  // khuôn mặt
  const HD = spline([[-r * .95, -r * .15], [-r * .8, -r * .75], [-r * .2, -r * 1.0], [r * .45, -r * .92], [r * .9, -r * .5], [r * 1.0, r * .05], [r * .88, r * .6], [r * .42, r * .96], [-r * .15, r * .95], [-r * .7, r * .66]]);
  shape(HD, { fill: c.skin, lw: 7, shade: () => {
    fillOnly(spline([[-r * 1.3, -r * .4], [-r * .62, -r * .2], [-r * .58, r * .5], [-r * .2, r * 1.2], [-r * 1.3, r * 1.2]]), c.skinS, { boil: .4 });
    if (c.cheek) { fillOnly(ell(-r * .05, r * .42, r * .17, r * .1, 12), c.cheek, { boil: .3 }); fillOnly(ell(r * .7, r * .4, r * .12, r * .09, 12), c.cheek, { boil: .3 }); }
    if (c.stubble) { for (let i = 0; i < 28; i++) dot(-r * .2 + hash(i * 3.1) * r * 1.0, r * .55 + hash(i * 7.7) * r * .35, 2, '#7a5236'); }
  } });
  // tóc trên đầu
  const hairCap = {
    pigtails: [[-r * 1.0, r * .1], [-r * .98, -r * .6], [-r * .4, -r * 1.1], [r * .35, -r * 1.08], [r * .92, -r * .62], [r * .98, -r * .3], [r * .75, -r * .42], [r * .55, -r * .3], [r * .35, -r * .45], [r * .1, -r * .32], [-r * .15, -r * .5], [-r * .55, -r * .2]],
    pony: [[-r * 1.0, r * .05], [-r * .98, -r * .62], [-r * .4, -r * 1.1], [r * .35, -r * 1.08], [r * .95, -r * .6], [r * .9, -r * .42], [r * .3, -r * .62], [-r * .5, -r * .25]],
    long: [[-r * 1.0, r * .3], [-r * .98, -r * .62], [-r * .4, -r * 1.1], [r * .35, -r * 1.08], [r * .95, -r * .6], [r * .92, -r * .44], [r * .2, -r * .6], [-r * .55, -r * .2], [-r * .75, r * .3]],
    short: [[-r * .98, -r * .05], [-r * .96, -r * .66], [-r * .4, -r * 1.1], [r * .35, -r * 1.08], [r * .92, -r * .62], [r * .88, -r * .5], [r * .4, -r * .68], [-r * .5, -r * .5], [-r * .7, -r * .05]],
    messy: [[-r * .98, -r * .05], [-r * 1.05, -r * .7], [-r * .9, -r * 1.2], [-r * .55, -r * 1.05], [-r * .3, -r * 1.45], [0, -r * 1.1], [r * .3, -r * 1.42], [r * .5, -r * 1.05], [r * .95, -r * 1.2], [r * .92, -r * .55], [r * .4, -r * .66], [-r * .5, -r * .5], [-r * .7, -r * .05]],
  }[c.hair.t];
  if (hairCap) shape(spline(hairCap), { fill: c.hair.c, lw: 7 });
  if (c.hair.t === 'bun') shape(ell(-r * .6, -r * .55, r * .4, r * .35, 18), { fill: c.hair.c, lw: 6 });
  // mắt
  const lid = P.blink ? 1 : clamp(P.lid ?? .12, 0, 1), look = P.look || [0, 0], pu = (P.pupil ?? r * .065) * (P.eyeK ?? 1);
  const shk = ner ? (hash(Math.floor((P.t || 0) * 24) * 1.7) - .5) * 3 * ner : 0;
  const eo = { lid, look, pupil: pu, skin: c.skin, lower: P.lower || 0, jitter: shk, happy: P.happy, closed: P.closed };
  const ek = K * (P.eyeK ?? 1);
  eye(r * .05, -r * .06, r * .27 * ek, r * .32 * ek, eo);
  eye(r * .57, -r * .08, r * .21 * ek, r * .27 * ek, eo);
  if (c.wrinkles) { stroke(arc(-r * .35, -r * .02, r * .12, r * .1, Math.PI * .7, Math.PI * 1.3, 6), 3.5); stroke(arc(r * .2, r * .5, r * .3, r * .2, Math.PI * 1.1, Math.PI * 1.4, 6), 3.5); }
  // lông mày
  const b = P.brow ?? 0, by = -r * .46 - (P.lid > .5 ? -r * .06 : 0);
  stroke([[-r * .18, by + r * .02 - b * r * .02], [r * .22, by - b * r * .12]], 7, { line: c.hair.t === 'bun' ? '#8a8490' : INK });
  stroke([[r * .42, by - b * r * .12], [r * .74, by + r * .03 - b * r * .02]], 7, { line: c.hair.t === 'bun' ? '#8a8490' : INK });
  // kính đen (tụt xuống khi hoảng)
  if (c.shades) {
    const d = (P.shades ?? 0) * r * .42;
    for (const [ex, rx] of [[r * .05, r * .34], [r * .58, r * .27]]) shape(rr(ex - rx, -r * .3 + d, rx * 2, r * .48, r * .12), { fill: '#1d1a2b', lw: 6, shade: () => stroke([[ex - rx * .5, -r * .2 + d], [ex - rx * .1, -r * .26 + d]], 4, { line: '#8a86a8' }) });
    stroke([[r * .38, -r * .16 + d], [r * .32, -r * .16 + d]], 6); stroke([[-r * .29, -r * .14 + d], [-r * .68, -r * .02]], 6);
  }
  // mũi, miệng, râu
  shape(ell(r * .86, r * .2, r * .11, r * .1, 12), { fill: c.skinS, lw: 5 });
  if (c.mustache) shape(spline([[r * .3, r * .38], [r * .62, r * .3], [r * .92, r * .4], [r * .62, r * .46]]), { fill: '#2a2026', lw: 5 });
  const m = P.mouth || {};
  mouth(r * .48, r * .56, r * .46, { o: m.o || 0, w: m.w ?? 1, sm: m.sm ?? .3, skew: m.skew || 0, lw: 6 });
  // mũ / nón
  if (c.hat === 'cap') { shape(spline([[-r * 1.02, -r * .42], [-r * .9, -r * .95], [-r * .2, -r * 1.22], [r * .6, -r * 1.05], [r * 1.0, -r * .55]]), { fill: c.capC, lw: 7, shade: () => fillOnly(ell(-r * .5, -r * .8, r * .5, r * .4, 14), c.capS, { boil: .3 }) }); shape(spline([[r * .55, -r * .62], [r * 1.65, -r * .55], [r * 1.7, -r * .42], [r * .6, -r * .44]]), { fill: c.capS, lw: 6 }); }
  if (c.hat === 'nonla') { shape(spline([[-r * 2.0, -r * .4], [-r * .2, -r * 2.05], [r * .2, -r * 2.05], [r * 2.0, -r * .42], [0, -r * .3]]), { fill: '#efe1b4', lw: 7, shade: () => { fillOnly([[-r * 2.2, -r * .3], [0, -r * 2.2], [-r * .1, -r * .2]], '#d9c58c', { boil: .3 }); for (let k = 1; k < 4; k++) stroke(quad([-r * 2 + k * r * .45, -r * .45 - k * r * .38], [0, -r * .9 - k * r * .2], [r * 2 - k * r * .45, -r * .45 - k * r * .38], 10), 3, { line: '#c4ab6c' }); } }); stroke(quad([-r * .78, -r * .3], [-r * .7, r * .6], [-r * .1, r * .98], 10), 3, { line: '#d8322a' }); }
  if (c.hat === 'police') { shape(spline([[-r * .95, -r * .5], [-r * 1.05, -r * 1.1], [r * .2, -r * 1.35], [r * 1.05, -r * 1.05], [r * .95, -r * .5]]), { fill: '#3f8a52', lw: 7, shade: () => fillOnly(rect(-r * 1.2, -r * .78, r * 2.4, r * .26), '#c8322a', { boil: .3 }) }); shape(spline([[r * .3, -r * .55], [r * 1.5, -r * .45], [r * 1.45, -r * .34], [r * .3, -r * .4]]), { fill: '#1e1a24', lw: 5 }); shape(ell(r * .35, -r * .98, r * .16, r * .16, 14), { fill: '#f2d04a', lw: 4 }); dot(r * .35, -r * .98, r * .05, '#d8322a'); }
  if (c.hat === 'guard') { shape(spline([[-r * .98, -r * .5], [-r * .95, -r * 1.05], [r * .2, -r * 1.25], [r * 1.0, -r * .95], [r * .95, -r * .5]]), { fill: '#787e40', lw: 7 }); shape(spline([[r * .3, -r * .55], [r * 1.5, -r * .45], [r * 1.45, -r * .34], [r * .3, -r * .4]]), { fill: '#3a3a26', lw: 5 }); }
  if (c.hat === 'helmet' || P.helmet) { const hc = P.helmet || c.helmC; shape(spline([[-r * 1.05, -r * .3], [-r * 1.0, -r * .9], [-r * .3, -r * 1.25], [r * .6, -r * 1.12], [r * 1.05, -r * .55], [r * .9, -r * .38]]), { fill: hc, lw: 7, shade: () => fillOnly(ell(-r * .5, -r * .7, r * .5, r * .45, 14), 'rgba(0,0,0,.18)', { boil: .3 }) }); stroke([[-r * .7, -r * .2], [-r * .3, r * .7]], 3); }
}

// —— chó Lu (chó cỏ vàng) ——
// P: {x,y,s,face,t,run (pha chạy, null=đứng), bark (độ há miệng), tail, look, sit, bite (kéo vải)}
export function dog(P) {
  const f = P.face ?? 1, t = P.t || 0;
  push(); translate(P.x, P.y + (P.bob || 0)); scale((P.s ?? 1) * f, (P.s ?? 1) * (P.sq ?? 1));
  const col = '#e8b25a', colS = '#c98f3a', ear = '#8a5a2a';
  const ph = P.run, legs = [[-48, 1], [-30, -1], [44, -1], [60, 1]];
  // đuôi
  const wag = Math.sin(t * (P.wagF ?? 14)) * .5;
  push(); translate(-72, -86); rotate(-.9 + wag * .6); shape(noodle([0, 0], [-10, -56], -14, 14, 8), { fill: col, lw: 6 }); pop();
  for (const [lx, k] of legs) {
    let dx = 0, dy = 0;
    if (ph != null) { const a = ph * TAU + k * 1.6 + (lx > 0 ? 1.2 : 0); dx = Math.sin(a) * 22; dy = -Math.max(0, Math.cos(a)) * 14; }
    if (P.sit && lx < 0) { shape(ell(lx + 10, -26, 34, 26, 16), { fill: colS, lw: 6 }); continue; }
    shape(noodle([lx, -64], [lx + dx, -8 + dy], 0, 17, 14), { fill: k > 0 ? colS : col, lw: 6 });
    shape(ell(lx + dx + 6, -6 + dy, 13, 8, 10), { fill: col, lw: 5 });
  }
  const by = P.sit ? -70 : -78, bt = P.sit ? -.35 : 0;
  push(); translate(0, by); rotate(bt);
  shape(ell(0, 0, 84, 40, 30), { fill: col, lw: 7, shade: () => { fillOnly(ell(-10, 30, 90, 20, 20), colS, { boil: .3 }); fillOnly(ell(-30, -10, 22, 16, 12), '#f6d79a', { boil: .3 }); } });
  pop();
  // đầu
  const hx = P.sit ? 58 : 82, hy = P.sit ? -150 : -120, bark = P.bark || 0;
  push(); translate(hx, hy); rotate((P.headA ?? 0) - bark * .15);
  shape(ell(-30, 2, 14, 30, 12), { fill: ear, lw: 5 });
  shape(spline([[-36, -30], [10, -40], [40, -16], [72, -10], [80, 8], [70, 22], [40, 26], [0, 34], [-34, 20]]), { fill: col, lw: 7, shade: () => fillOnly(ell(-20, 20, 30, 18, 14), colS, { boil: .3 }) });
  if (bark > .05) { const h = bark * 30; shape([[30, 18], [78, 14], [74, 18 + h], [34, 26 + h * .4]], { fill: '#4a1a2a', lw: 5, shade: () => fillOnly(ell(54, 20 + h * .8, 14, 7, 10), '#e8637a', { boil: .2 }) }); }
  if (P.bite) prop('cloth', 76, 26, .3);
  dot(80, 2, 8);
  eye(18, -14, 15, 17, { look: P.look || [.4, 0], pupil: 5, skin: col, lid: P.lid || 0, lw: 5 });
  shape(spline([[-6, -30], [20, -46], [30, -16], [8, 0]]), { fill: ear, lw: 5 });   // tai trước cụp
  pop();
  // vòng cổ đỏ
  shape(rr(46, -112, 16, 40, 6), { fill: '#d8322a', lw: 5 });
  pop();
}
