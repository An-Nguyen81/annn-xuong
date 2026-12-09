// XÓM CẢNH GIÁC – Tập 1 "Chú là bạn của mẹ" — Sci-Fi Sitcom Toon
if (new URLSearchParams(location.search).get('sheet')) { await import('./sheet.js'); throw 0; }
import { clamp, lerp, seg, ss, eo, ei, eio, back, spring, hash, TAU } from '/core/lib.js';
import { W, H, INK, init, frame, g, push, pop, translate, rotate, scale, shape, fillOnly, stroke, ell, arc, rr, rect, spline, dot, text, screenRect, reset, quad, noodle } from './toon.js';
import { C, WHO, person, dog, gadget, hand, sweat } from './cast.js';
import * as St from './sets.js';
import { DUR, q, VO, NO_BURN, SHOTS, shotAt, WIPES, T, CUES, AMB } from './story.js';

init(document.getElementById('c'));
const J = async f => { try { const r = await fetch(f); if (r.ok) return await r.json(); } catch (e) { } return null; };
const LINES = await J('lines_vi.json'), DURS = (await J('voices/dur.json')) || {}, LIPS = (await J('voices/lips.json')) || {}, WORDS = (await J('voice/words.json')) || {};
const LINE = Object.fromEntries(LINES.map(l => [l.id, l]));
const vdur = id => DURS[id] ?? LINE[id].text.length * .07;
const GX = St.GATE_X, GLOW = St.GLOW;

// —— vai phụ: học sinh + phụ huynh ——
for (let i = 0; i < 6; i++) C['K' + i] = { ...C.NU, top: { t: 'tee', c: '#fbfbf7', s: '#d9dcea' }, bot: i % 2 ? { t: 'shorts', c: '#2f5fa8', s: '#234a88' } : { t: 'skirt', c: '#2f7fd8', s: '#2160a8' }, hair: i % 2 ? { t: 'short', c: '#2a1d24' } : { t: 'pony', c: '#3a2420' }, bag: ['#6bd0ff', '#ffd23a', '#9be37a', '#ff9a6b', '#c49aff', '#ff6b6b'][i], bagS: '#6a6276', cheek: null, sock: i % 2 ? null : '#ffffff', skin: i % 3 ? '#f6cfa6' : '#e9b98c', skinS: '#c98f62' };
for (let i = 0; i < 4; i++) C['A' + i] = { ...C.PAR, top: { t: 'tee', c: ['#e86a8a', '#6ab0e8', '#e8c86a', '#8ad86a'][i], s: ['#c44a6a', '#4a90c8', '#c8a84a', '#6ab84a'][i] }, hair: i % 2 ? { t: 'pony', c: '#2a1d24' } : { t: 'short', c: '#2a2026' }, hat: i % 3 === 0 ? 'helmet' : null, helmC: ['#ff6a3d', '#3d6bd8', '#ffd23a', '#9a4fd8'][i] };

// —— nhép miệng + diễn ——
function talk(who, t) {
  const tq = q(t);
  for (const [id, t0] of Object.entries(VO)) {
    const L = LINE[id]; if (!L || L.who !== who) continue;
    if (tq >= t0 && tq < t0 + vdur(id)) { const k = Math.floor((tq - t0) * 24), lp = LIPS[id]; const o = lp ? (lp.o[k] ?? 0) : .4, b = lp ? (lp.b[k] ?? .5) : .5; return { o, w: .8 + .45 * b - .2 * o, talking: true }; }
  }
  return { o: 0, w: 1, talking: false };
}
const SEED = { NU: 1, MOM: 2, DAD: 3, HM: 4, BG: 5, B4: 6, TEA: 7, GUA: 8, QTD: 9, PAR: 10, XO1: 11, XO2: 12 };
const blinks = (t, s) => { const k = Math.floor(t * 12), per = 34 + Math.floor(hash(s) * 24); return (k + Math.floor(hash(s * 3.3) * per)) % per < 2; };
function A(c, t, o = {}) {
  const m = talk(c, t), tq = q(t), sd = SEED[c] ?? c.charCodeAt(1);
  const P = { c, x: 0, y: 900, s: 1, face: 1, t, blink: blinks(t, sd), sq: 1 + .008 * Math.sin(tq * 2.3 + sd), headTilt: m.talking ? (m.o - .3) * .08 : Math.sin(tq * 1.3 + sd) * .02, ...o };
  P.mouth = o.mouth ? o.mouth : { o: Math.min(1, m.o * (o.mk ?? 1)), w: m.w, sm: o.sm ?? .3 };
  if (o.blink === undefined) P.blink = blinks(t, sd); else P.blink = o.blink;
  return P;
}
const legsWalk = (tq, on, amp = 22, f = 12) => on ? [[Math.sin(tq * f) * amp, -Math.max(0, Math.cos(tq * f)) * 14], [-Math.sin(tq * f) * amp, -Math.max(0, -Math.cos(tq * f)) * 14]] : [[0, 0], [0, 0]];
const armsSwing = (tq, c, amp = .3, f = 12) => { const a = C[c].arm; return { armR: { h: [-Math.sin(tq * f) * a * amp, a * .93], bend: 12 }, armL: { h: [Math.sin(tq * f) * a * amp, a * .93], bend: -12 } }; };
function walker(c, t, t0, t1, x0, x1, o = {}) {
  const tq = q(t), on = tq >= t0 && tq < t1, x = lerp(x0, x1, seg(tq, t0, t1)), run = o.run;
  const [lL, lR] = legsWalk(tq, on, run ? 40 : 22, run ? 18 : 12);
  return A(c, t, { x, face: x1 >= x0 ? 1 : -1, legL: lL, legR: lR, ...(on ? armsSwing(tq, c, run ? .55 : .3, run ? 18 : 12) : {}), lean: on && run ? .16 : 0, bob: on ? -Math.abs(Math.sin(tq * (run ? 18 : 12))) * (run ? 10 : 5) : 0, ...o });
}
const landSq = (t, tl) => { const u = t - tl; if (u < 0 || u > .5) return 1; return 1 - .22 * Math.exp(-u * 9) * Math.cos(u * 30); };
const arcPos = (t, t0, t1, a, b, h) => { const u = clamp((t - t0) / (t1 - t0)); return [lerp(a[0], b[0], u), lerp(a[1], b[1], u) - Math.sin(u * Math.PI) * h]; };
function cam(cx, cy, z, shake = 0, t = 0) {
  reset(); translate(W / 2, H / 2);
  if (shake) { const f = Math.floor(t * 24); translate((hash(f) - .5) * shake * 2, (hash(f + 77) - .5) * shake * 2); }
  scale(z); translate(-cx, -cy);
}
const shakeAt = (t, rng, amp) => rng.reduce((s, a) => s + (t >= a && t < a + .5 ? amp * (1 - (t - a) / .5) : 0), 0);

// —— chữ trên hình (ghi lại cho readcheck) ——
let TX = [];
function otext(id, str, x, y, o = {}) {
  const font = o.font || '800 60px "Baloo 2"'; reset(); g.font = font;
  const w = g.measureText(str).width, hh = parseFloat(font.match(/(\d+(\.\d+)?)px/)[1]);
  const al = o.align || 'center', x0 = al === 'center' ? x - w / 2 : al === 'left' ? x : x - w;
  text(str, x, y, { font, fill: o.fill || '#fff', align: al, outlineW: o.outlineW ?? 12, outlineCol: o.outlineCol || INK });
  if (o.noRead !== true) TX.push({ id, text: str, x0, y0: y - hh * .6, x1: x0 + w, y1: y + hh * .6, ...(o.pass ? { pass: true } : {}) });
}
function chip(id, str, x, y, col, o = {}) {   // thẻ chữ bo tròn, viền sôi
  const font = o.font || '800 46px "Baloo 2"'; reset(); g.font = font;
  const w = g.measureText(str).width + 56, h = o.h || 74, s = o.s ?? 1;
  push(); translate(x, y); scale(s); shape(rr(-w / 2, -h / 2, w, h, 22), { fill: col, lw: 7 }); pop();
  if (s > .6) otext(id, str, x, y + 3, { font, fill: o.fg || '#fff', outlineW: o.ow ?? 0, noRead: o.noRead });
  return w;
}

// —— bong bóng mật khẩu phát sáng (vật duy nhất được phát sáng) ——
function glowBubble(x, y, u, t, label = 'BÍ MẬT') {
  if (u <= 0) return; const s = back(clamp(u * 3), 1.6) * (u > .92 ? 1 - (u - .92) / .08 : 1);
  reset(); g.font = '800 62px "Baloo 2"'; const lw_ = g.measureText(label).width, sx = Math.max(1, (lw_ + 190) / 360);
  push(); translate(x, y); scale(s); push(); scale(sx, 1);
  for (let k = 0; k < 2; k++) shape(ell(0, 0, 230 + k * 40 + Math.sin(t * 6 + k) * 8, 150 + k * 30, 40), { fill: `rgba(124,245,210,${.28 - k * .1})`, line: null, stroke: false });
  shape(spline([[-190, -40], [-150, -110], [0, -130], [150, -110], [190, -30], [150, 60], [40, 80], [0, 140], [-20, 82], [-150, 60]]), { fill: '#eafff8', lw: 7, line: '#178a6c' });
  // biểu tượng "suỵt": mặt tròn + ngón tay trên môi
  pop(); const ix = -100 * sx - (sx - 1) * 20;
  shape(ell(ix, -26, 52, 52, 26), { fill: '#ffd23a', lw: 6 }); dot(ix - 18, -40, 6); dot(ix + 16, -40, 6); stroke([[ix - 14, -6], [ix + 14, -6]], 6);
  shape(rr(ix - 6, -36, 14, 52, 7), { fill: '#f6cfa6', lw: 5 });
  for (let k = 0; k < 4; k++) { const a = t * 2 + k * TAU / 4; dot(Math.cos(a) * 200, Math.sin(a) * 120, 7, GLOW); }
  pop();
  if (s > .6) otext('glow' + Math.round(x), label, x + (ix + 60 + lw_ / 2) * s, y - 20 * s, { font: `800 ${Math.round(62 * s)}px "Baloo 2"`, fill: '#178a6c', outlineW: 0 });
}
function thought(x, y, str, u) {   // bong bóng suy nghĩ
  if (u <= 0) return; const s = back(clamp(u * 4), 1.5);
  reset(); g.font = '800 50px "Baloo 2"'; const w = g.measureText(str).width + 80;
  for (let k = 0; k < 3; k++) { push(); translate(x - w * .25 - k * 34, y + 70 + k * 36); scale(s); shape(ell(0, 0, 18 - k * 4, 14 - k * 3, 12), { fill: '#fff', lw: 5 }); pop(); }
  push(); translate(x, y); scale(s); shape(spline([[-w / 2, -10], [-w / 2 + 30, -56], [0, -66], [w / 2 - 30, -56], [w / 2, -6], [w / 2 - 30, 50], [0, 60], [-w / 2 + 30, 50]]), { fill: '#fff', lw: 7 }); pop();
  if (s > .6) otext('thought', str, x, y + 4, { font: '800 50px "Baloo 2"', fill: INK, outlineW: 0 });
}
function burst(x, y, str, s, col = '#ffd23a', rot = -.08, id = 'burst') {   // chữ hiệu ứng (GÂU!, RENG RENG!)
  if (s <= 0) return; push(); translate(x, y); rotate(rot); scale(s);
  const p = []; for (let i = 0; i < 22; i++) { const a = i / 22 * TAU, r = i % 2 ? 120 : 170; p.push([Math.cos(a) * r * 1.6, Math.sin(a) * r]); }
  shape(p, { fill: col, lw: 7 }); pop();
  if (s > .6) otext(id, str, x, y + 8, { font: `800 ${Math.round(80 * s)}px "Baloo 2"`, fill: '#fff', outlineW: 12, pass: true });
}
function stars(x, y, t) { for (let k = 0; k < 3; k++) { const a = t * 5 + k * TAU / 3; St.star(x + Math.cos(a) * 80, y + Math.sin(a) * 26, 18, '#ffd23a'); } }

// —— đám đông cổng trường ——
function gateCrowd(t, o = {}) {
  const tq = q(t);
  [['A0', 1180, 1], ['A1', 1330, -1], ['A2', 2600, -1], ['A3', 2720, 1]].forEach(([c, x, f], i) => person(A(c, t, { x, face: f, look: [f * .3, 0], s: .97 })));
  if (o.kids !== false) {
    const t0 = o.kidsFrom ?? -99;
    for (let i = 0; i < 6; i++) {
      const st = t0 + i * .55, dir = i % 2 ? -1 : 1, d = 520 + i * 90;
      if (t < st) continue;
      const P = walker('K' + i, t, st, st + 4.2, GX + (i % 3) * 30 - 30, GX + dir * d);
      person({ ...P, s: .92 });
    }
  }
}
function moto2(c, x, t, o = {}) {   // người lái xe máy (ngồi)
  St.moto(x, 900, 1, { col: o.col || '#3d6bd8', colS: o.colS || '#2a4ea8', t, face: o.face ?? 1, shake: o.shake || 0, wheel: o.wheel || 0, police: o.police, puff: o.puff || 0 });
  const f = o.face ?? 1, cs = C[c];
  person(A(c, t, { x: x - 20 * f, y: 750 + cs.leg, face: f, sit: true, armR: { h: [110, 40], bend: 20, fist: true }, armL: { h: [100, 50], bend: -20, fist: true }, helmet: o.helmet, ...o.p }));
}

// ———————————————— các cú máy ————————————————
const SH = {};
// HOOK
SH.h_wide = (t, tq) => {
  cam(1990, 600, lerp(.78, .84, seg(t, 0, 4.2)));
  St.street(t, { pal: 'pm' }); gateCrowd(t, { kidsFrom: -3 });
  person(A('NU', t, { x: 1960, look: [Math.sin(tq * 1.5) * .7, -.1] }));
  St.cart(3600, 900, 1, { t });
};
function hookHM(t, tq, u) {   // Hai Mập khom người, tay đeo găng chìa ra
  person(A('HM', t, { x: 2330, face: -1, lean: .22, sq: .9, armR: { h: [lerp(30, 150, u), lerp(140, 55, u)], bend: 10 }, armL: { h: [-10, 140], bend: -10 }, sm: 1, mouth: { o: 0, w: 1.2, sm: 1 } }));
}
SH.h_hand = (t, tq) => {
  cam(2070, 770, 2.6);
  St.street(t, { pal: 'pm' });
  person(A('NU', t, { x: 1960, look: [.6, -.3], lid: .15 }));
  hookHM(t, tq, ss(seg(tq, 4.6, 7.4)));
};
SH.h_push = (t, tq) => {
  cam(lerp(1975, 1985, ss(seg(t, 8.5, 12))), lerp(640, 652, seg(t, 8.5, 12)), lerp(2.2, 3.5, ei(seg(t, 8.5, 12))));
  St.street(t, { pal: 'pm' });
  const u = ss(seg(tq, 9.2, 11)); person(A('NU', t, { x: 1960, look: [.7, -.3], lid: lerp(.15, .42, u), lower: lerp(0, .3, u), brow: lerp(0, -.6, u), sm: lerp(.3, -.2, u) }));
  hookHM(t, tq, 1);
};
SH.h_freeze = (t) => {
  SH.h_push(11.96, q(11.96));
  reset(); screenRect('#2a1838', .32);
  const u = seg(t, 12.15, 12.5), s = back(u, 2);
  if (u > 0) { push(); translate(960, 160); scale(s); shape(rr(-760, -70, 1520, 140, 30), { fill: '#ffd23a', lw: 8 }); pop(); if (s > .6) otext('hookq', 'Bé Nu sẽ đi theo chú này… hay không?', 960, 166, { font: '800 68px "Baloo 2"', fill: INK, outlineW: 0 }); }
};
// NHẠC HIỆU
SH.title = (t, tq) => {
  reset(); St.street(0, { pal: 'pm' }); screenRect('#5ab8ff', .55);
  reset(); translate(0, 120); scale(1);
  const run = (c, delay, o = {}) => { const st = 20 + delay; if (t < st) return; const P = walker(c, t, st, st + 5.4, -300, 2300, { run: true, ...o }); person({ ...P, s: .62, y: 900 }); };
  push(); run('NU', 0); run('MOM', .4); run('DAD', .8, { sweat: tq }); pop();
  if (t > 21.4) { const x = lerp(-500, 2400, seg(tq, 21.4, 26.8)); St.cart(x, 900, .6, { t }); person({ ...walker('B4', t, 21.4, 26.8, -400 + 190, 2500 + 190), s: .62, holdR: 'none' }); }
  run('TEA', 2.2); run('GUA', 2.6); run('QTD', 3.0);
  run('HM', 3.6, { nerv: 1, shades: .3 }); run('BG', 3.9, { nerv: 1 });
  // cả xóm quay lại xếp hàng chào dưới logo
  [['NU', 430], ['MOM', 560], ['DAD', 690], ['TEA', 820], ['GUA', 1180], ['QTD', 1310], ['B4', 1450], ['HM', 1620], ['BG', 1760]].forEach(([c, x], i) => {
    const st = 29.4 + i * .16, ar = st + 1.3; if (t < st) return;
    const bad = c === 'HM' || c === 'BG', wv = Math.sin(tq * 9 + i);
    const P = t < ar ? walker(c, t, st, ar, 2150 + i * 40, x, { run: true }) : A(c, t, { x, face: bad ? -1 : 1, look: bad ? [-.6, .1] : [.2, -.2], sm: bad ? -.3 : .9,
      ...(bad ? { nerv: .6, sweat: tq, brow: .8 } : { armR: { h: [60, -150 + wv * 25], bend: 30 }, happy: Math.floor(tq / 1.5 + i) % 3 === 0 }),
      ...(c === 'B4' ? { holdL: 'broom', propO: { ra: -1.3 }, armL: { h: [60, 80], bend: -20 } } : {}), sq: landSq(t, ar) });
    person({ ...P, s: .62 });
  });
  const lx = t < 26.4 ? lerp(-300, 960, seg(tq, 24.0, 26.4)) : 960;
  if (t > 24.0) dog({ x: lx, y: 900, s: .9, t, run: t < 26.4 ? tq * 2.2 : null, sit: t > 26.6, bark: t > T.luBark && t < T.luBark + .5 ? .9 : 0, wagF: 18 });
  reset(); if (t > T.luBark) burst(1220, 690, 'GÂU!', back(seg(t, T.luBark, T.luBark + .2), 2) * (1 - seg(t, T.luBark + 1.1, T.luBark + 1.3)) * .7, '#ff7a3a', -.1, 'gau1');
  // logo
  const u = seg(q(t), T.logo, T.logo + .25), s = back(u, 2.4) * (1 - seg(t, 37.6, 38));
  if (u > 0) {
    reset(); translate(960, 250); rotate(-.04); scale(s);
    shape(rr(-700, -120, 1400, 240, 60), { fill: '#ff5fa2', lw: 9 });
    shape(rr(-670, -96, 1340, 192, 46), { fill: '#fff3d6', lw: 6 });
    for (let i = 0; i < 4; i++) { const x = [-640, 620, -560, 580][i], y = [-110, -100, 110, 108][i], r = 18 + 8 * Math.sin(t * 5 + i); St.star(x, y, r, '#ffd23a'); }
    if (s > .6) { otext('logo', 'XÓM CẢNH GIÁC', 966, 270, { font: '800 150px "Baloo 2"', fill: '#2f7fd8', outlineW: 18 }); }
  }
  const e = seg(t, T.epi, T.epi + .3) * (1 - seg(t, 37.6, 38));
  if (e > 0) { reset(); g.globalAlpha = e; chip('epi', 'Tập 1: Chú là bạn của mẹ', 960, 455, '#2f7fd8', { font: '800 64px "Baloo 2"', h: 100 }); otext('disc', 'Phim hoạt hình mô phỏng nhằm mục đích cảnh báo', 960, 560, { font: '800 44px "Baloo 2"', fill: '#fff', outlineW: 10 }); g.globalAlpha = 1; }
};
// BẾP
const NUK = { x: 820, y: 772 }, MOMK = 615, DADK = 1600;
function kitchenScene(t, tq, o = {}) {
  St.kitchen(t, { table: false, clock: 6.75 + (t - 38) / 3600 });
  St.stool(NUK.x, 680); St.stool(DADK, 760);
  dog({ x: 1280, y: 900, s: .8, face: -1, t, sit: true, look: [.3, -.2], wagF: 6 });
  const brd = Math.sin(tq * 6) * 8;
  const mom = A('MOM', t, { x: MOMK, look: [.3, .3], armR: { h: [50 + brd, 10], bend: 30 }, armL: { h: [100, 30 - brd], bend: -10 }, ...o.mom });
  person(mom);
  person(A('NU', t, { x: NUK.x, y: NUK.y, sit: true, noBag: true, look: [.4, -.1], armR: { h: [40, 70], bend: 10 }, armL: { h: [30, 74], bend: -10 }, hairSwing: Math.sin(tq * 6) * .08, ...o.nu }));
  person(A('DAD', t, { x: DADK, y: 760 + 165, face: -1, sit: true, look: [.2, .5], lid: .3, holdR: 'phone', armR: { h: [90, 30], bend: 30 }, armL: { h: [80, 60], bend: -20 }, ...o.dad }));
  St.kitchenTable(t);
}
SH.k_wide = (t, tq) => { cam(1150, 560, lerp(.92, .98, seg(t, 38, 43.6))); kitchenScene(t, tq, { dad: { holdL: 'chopsticks', armL: { h: [120, 0 + Math.sin(tq * 4) * 20], bend: -30 } } }); };
SH.k_two = (t, tq) => { cam(770, 560, 1.75); kitchenScene(t, tq, { nu: { look: [-.6, -.4] } }); };
SH.k_nu = (t, tq) => { cam(840, 560, 2.7); kitchenScene(t, tq, { nu: { look: [-.5, -.5], brow: .3, sm: .8, armR: { h: [60, -60], bend: 40, fist: true } } }); };
SH.k_whisper = (t, tq) => {
  cam(760, 520, 2.55);
  const u = ss(seg(tq, 59.3, 59.7));
  kitchenScene(t, tq, { mom: { lean: lerp(0, .3, u), look: [.6, .4], armR: { h: [80, 40], bend: 20 }, armL: { h: [60, 80], bend: -10 } }, nu: { face: -1, x: NUK.x - 10, look: [.5, -.3], armR: { h: [40, -70], bend: 40 }, mk: .6, happy: t > 60.8, sm: .9 } });
  reset(); const g0 = T.whisperGlow; const gu = seg(t, g0[0], g0[1]);
  cam(760, 520, 2.55); push(); reset(); pop();
  reset(); glowBubble(1240, 300, gu, t);
};
SH.k_dad = (t, tq) => { cam(1590, 520, 2.3); kitchenScene(t, tq, { dad: { look: [.1, -.2], lid: .1, brow: .6, eyeK: 1.1, propO: { glow: true } } }); };
SH.k_whip = (t, tq) => { const u = eio(seg(t, 68.2, 68.7)); cam(lerp(1590, 700, u), lerp(520, 500, u), lerp(2.3, 2.4, u)); kitchenScene(t, tq, { mom: { look: [1, -.2], lid: .5, brow: -1 } }); speedLines(t, 1); };
SH.k_mom = (t, tq) => { cam(700, 500, 2.4); kitchenScene(t, tq, { mom: { look: [1, -.2], lid: .48, brow: -1, sm: -.4, armR: { h: [60, 120], bend: 30, fist: true }, armL: { h: [80, 110], bend: -30 } } }); };
SH.k_wide2 = (t, tq) => {
  cam(1150, 560, 1.0);
  const g_ = seg(tq, T.gulpDad - .1, T.gulpDad + .3);
  kitchenScene(t, tq, { mom: { look: [1, 0], lid: .45, brow: -1 }, nu: { happy: true, mouth: { o: .4 + .2 * Math.sin(tq * 20), w: 1, sm: 1 } }, dad: { look: [-.6, 0], sweat: tq * .8, nerv: .4, mouth: { o: 0, w: .6, sm: -.6 }, sq: 1 - Math.sin(g_ * Math.PI) * .04 } });
};
function speedLines(t, a) { reset(); for (let k = 0; k < 18; k++) { const y = 60 + hash(k * 3.1 + Math.floor(t * 24)) * 960, x = hash(k * 7.7) * 1920; stroke([[x - 300, y], [x + 300, y]], 6, { line: `rgba(255,255,255,${.75 * a})`, boil: 0 }); } }
// HẺM: mẹ dắt Nu đi học
SH.alley = (t, tq) => {
  const mx = lerp(150, 2350, seg(tq, 74.6, 89.6)), nx = mx + 190;
  cam(mx + 260, 560, .9);
  St.alley(t);
  St.cart(2650, 900, 1, { t, face: -1 });
  const wave = t > 82.5 && t < 86.5;
  person(A('B4', t, { x: 2860, face: -1, look: [-.5, 0], armR: wave ? { h: [60, -150 + Math.sin(tq * 14) * 30], bend: 30 } : { h: [10, 150], bend: 14 }, sm: .9, mouth: wave ? { o: .3, w: 1, sm: 1 } : undefined }));
  const [lL, lR] = legsWalk(tq, true);
  const lu = t > 86 ? lerp(2700, mx + 50, seg(tq, 86, 88.5)) : 2560;
  dog({ x: t > 86 ? Math.min(lu, mx - 120 + (t - 86) * 0) : 2560, y: 900, s: .8, face: t > 86 ? 1 : -1, t, run: t > 86 ? tq * 2 : null, sit: t <= 86, wagF: 14, bark: t > 86 && t < 86.4 ? .8 : 0 });
  person(A('MOM', t, { x: mx, legL: lL, legR: lR, bob: -Math.abs(Math.sin(tq * 12)) * 5, armR: { h: [60, 112], bend: 10 }, look: [.3, .2], sm: .6 }));
  const [nL, nR] = legsWalk(tq + .2, true, 18, 14);
  person(A('NU', t, { x: nx, legL: nL, legR: nR, bob: -Math.abs(Math.sin(tq * 14)) * 6, armL: { h: [-60, -40], bend: -20 }, look: [-.2, -.4], sm: .8, hairSwing: Math.sin(tq * 14) * .15 }));
};
// BỌN GIAN LẬP KẾ (buổi trưa, bảng màu nhạt nhẽo)
const BIKE = 2950;
function villains(t, tq, o = {}) {
  St.moto(BIKE, 900, 1, { col: '#9a6a4a', colS: '#7a4e34', old: true, t });
  person(A('BG', t, { x: BIKE + 70, y: 750 + C.BG.leg, face: -1, sit: true, holdR: o.banana !== false ? 'banana' : undefined, armR: { h: [70, 20 + Math.sin(tq * 2) * 6], bend: 30 }, armL: { h: [40, 110], bend: -10 }, look: [.4, 0], ...o.bg }));
  person(A('HM', t, { x: BIKE - 60, y: 750 + C.HM.leg, face: -1, sit: true, armR: { h: [60, 90], bend: 20 }, armL: { h: [50, 110], bend: -10 }, look: [.3, 0], ...o.hm }));
}
function cornerSet(t, o = {}) {
  St.street(t, { pal: o.pal || 'noon', sun: o.sun ?? .5, gateOpen: 0 });
  St.cart(3600, 900, 1, { t, face: 1 });
  person(A('B4', t, { x: 3830, face: -1, look: [-.8, 0], lid: .3, ...o.b4 }));
  if (o.peel) St.peel(2600, 902, 1);
}
SH.v_wide = (t, tq) => { cam(2900, 560, .8); cornerSet(t); villains(t, tq, { bg: { mouth: { o: Math.max(0, Math.sin(tq * 10)) * .5, w: .8, sm: .4 } } }); };
SH.v_two = (t, tq) => {
  cam(2985, 590, 1.9); cornerSet(t);
  const gest = Math.sin(tq * 3);
  villains(t, tq, { hm: { armR: { h: [110, -40 + gest * 30], bend: 40 }, sm: .9, look: [-.2, -.1] }, bg: { look: [-.6, 0], mouth: talk('BG', t).talking ? undefined : { o: Math.max(0, Math.sin(tq * 10)) * .4, w: .8, sm: .4 } } });
};
SH.v_bg = (t, tq) => { cam(3045, 520, 2.6); cornerSet(t); villains(t, tq, { bg: { look: [-.9, -.2], brow: .8, headTilt: .15 } }); };
SH.v_hm = (t, tq) => {
  cam(2930, 520, 2.6); cornerSet(t);
  const pause = t < 108.6, tw = pause && Math.floor(tq * 12) % 5 === 0;
  villains(t, tq, { hm: pause ? { shades: .35 + (tw ? .06 : 0), look: [.9, 0], brow: .8, sweat: tq * .8, mouth: { o: 0, w: .7, sm: -.4 } } : { shades: 0, sm: 1, armR: { h: [80, -80], bend: 40, fist: true }, brow: -.3 } });
};
SH.v_two2 = (t, tq) => {
  cam(2985, 590, 1.9); cornerSet(t);
  const hf = ss(seg(tq, 112.3, 112.8)), down = seg(tq, 113.4, 113.8);
  const up = { h: [lerp(60, 150, hf - down), lerp(90, -120, hf - down)], bend: 20 };
  villains(t, tq, { hm: { armR: up, sm: 1, look: [-.8, -.2] }, bg: { holdR: 'banana', armL: { h: [lerp(40, 140, hf - down), lerp(110, -110, hf - down)], bend: -20 }, sm: 1, look: [.8, -.2] } });
};
SH.v_peel = (t, tq) => {
  if (t < 115.4) {
    cam(2985, 590, 1.9); cornerSet(t);
    const u = seg(tq, 114.6, 114.9);
    villains(t, tq, { bg: { holdR: u < .5 ? 'banana' : undefined, armR: { h: [lerp(70, -60, u), lerp(20, -110, u)], bend: 30 }, look: [-.6, 0] } });
    if (t > T.peelToss) { const [x, y] = arcPos(t, T.peelToss, T.peelLand, [BIKE + 20, 640], [2600, 902], 240); St.peel(x, y, 1, t * 8); }
  } else {
    cam(2610, 860, 2.8); cornerSet(t);
    if (t < T.peelLand) { const [x, y] = arcPos(t, T.peelToss, T.peelLand, [BIKE + 20, 640], [2600, 902], 240); St.peel(x, y, 1, t * 8); }
    else { const sq_ = landSq(t, T.peelLand); push(); St.peel(2600, 902, 1.2 * (2 - sq_), 0); pop(); }
  }
};
SH.b4_cu = (t, tq) => {
  const back_ = ss(seg(t, 127.6, 129.2));
  cam(lerp(3810, 3640, back_), lerp(470, 560, back_), lerp(2.3, 1.3, back_)); cornerSet(t, { b4: { lid: .3, lower: .32, brow: -.7, look: [-1, 0], sm: -.2, holdR: undefined, armR: back_ > .5 ? { h: [-60, 40 + Math.sin(tq * 3) * 10], bend: 20, fist: true } : undefined } });
  dog({ x: 3420, y: 900, s: .85, face: -1, t, sit: t < 129, look: [-.6, 0], bark: t > 130 && t < 131.4 ? .25 + .15 * Math.sin(tq * 30) : 0, wagF: 2 });
  villains(t, tq);
  reset(); thought(1240, 200, 'Hai thằng này lạ hoắc.', seg(t, 120.0, 120.4) * (t < 127.6 ? 1 : 0));
};
SH.timelapse = (t, tq) => {
  const u = seg(t, 133, 150), pal = u < .5 ? 'noon' : u < .85 ? 'pm' : 'pm';
  cam(3000, 560, .74);
  St.street(t, { pal, sun: lerp(.5, .82, u), gateOpen: 0 }); St.cart(3600, 900, 1, { t });
  person(A('B4', t, { x: 3830, face: -1, armR: { h: [-40, 60 + Math.sin(t * 9) * 30], bend: 30 }, look: [-.3, .3] }));
  if (u > .15 && u < .45) person(A('A1', t, { x: 3420, face: 1, look: [.4, 0] }));
  villains(t, tq, { hm: { closed: true, headTilt: .25, mouth: { o: .2 + .1 * Math.sin(t * 3), w: .8, sm: 0 } }, bg: { closed: true, headTilt: -.2, banana: false } });
  reset(); const hh = 12 + Math.floor(u * 4.5 * 60) / 60, H_ = Math.floor(hh), M_ = Math.floor((hh - H_) * 60);
  otext('clock', `${String(H_).padStart(2, '0')}:${String(M_).padStart(2, '0')}`, 1640, 120, { font: '400 120px VT323', fill: '#ffd23a', outlineW: 14, pass: true });
  for (let k = 0; k < 2; k++) { const v = (t * .5 + k * .5) % 1; otext('zzz' + k, 'Z', 980 + v * 60 + k * 120, 360 - v * 120, { font: `800 ${40 + v * 30}px "Baloo 2"`, fill: '#fff', outlineW: 8, pass: true }); }
};
// TAN TRƯỜNG
SH.bell = (t, tq) => {
  cam(GX - 330, 410, 2.4); St.street(t, { pal: 'pm', gateOpen: 0 }); St.bell(GX - 330, 420, { ring: t > T.bell ? 1 : 0, t });
  reset(); burst(1300, 300, 'RENG RENG!', back(seg(t, T.bell, T.bell + .2), 2) * .75, '#ff5fa2', -.1, 'reng');
};
SH.gate_out = (t, tq) => {
  cam(1900, 600, .95); St.street(t, { pal: 'pm', gateOpen: ss(seg(tq, T.gateOpen, T.gateOpen + 1)) });
  St.cart(3600, 900, 1, { t });
  gateCrowd(t, { kidsFrom: 154.2 });
  const nuOut = 155.0;
  if (t > nuOut) { const walking = tq < 156.6; const P = walking ? walker('NU', t, nuOut, 156.6, GX, 1960) : A('NU', t, { x: 1960, look: [Math.sin(tq * 1.6) * .9, -.1] }); person(P); }
  villains(t, tq, { hm: { look: [-1, 0] }, bg: { banana: false, look: [-1, 0] } });
};
function jam(t, tq, dadO = {}) {
  St.intersection(t);
  [['A0', 300, '#c8322a'], ['A1', 1500, '#2fa36b'], ['A2', 1900, '#8a5ac8'], ['A3', -100, '#e8a83a']].forEach(([c, x, col]) => moto2(c, x, t, { col, colS: '#555', puff: .5, helmet: ['#ff6a3d', '#3d6bd8', '#ffd23a', '#9a4fd8'][x % 4] }));
  moto2('DAD', 960, t, { col: '#3d8bff', colS: '#2a6ad0', helmet: '#ffd23a', shake: 1, t, p: { sweat: tq * .7, nerv: .3, look: [.6, -.1], brow: .8, ...dadO } });
}
SH.inter = (t, tq) => { cam(1000, 560, 1.0); jam(t, tq, { armR: { h: [130, 20 + (T.horn.some(h => t > h && t < h + .4) ? 10 : 0)], bend: 20, fist: true } }); };
SH.watch = (t, tq) => {
  reset(); screenRect('#3d8bff'); push(); translate(960, 560);
  shape(rr(-900, -60, 1800, 160, 60), { fill: C.DAD.skin, lw: 8 });
  shape(rr(-170, -260, 340, 560, 60), { fill: '#2b2440', lw: 8 });
  shape(ell(0, 30, 230, 230, 50), { fill: '#e8e2d4', lw: 9, shade: () => fillOnly(ell(0, 30, 200, 200, 40), '#1e1a24', { boil: .2 }) });
  pop();
  otext('watch', Math.floor(t * 2) % 2 ? '16:35' : '16 35', 960, 600, { font: '400 170px VT323', fill: '#ff5a3a', outlineW: 0, pass: true });
};
SH.inter2 = (t, tq) => { cam(990, 440, 2.3); jam(t, tq, { armL: { h: [140, -120], bend: 40 }, closed: true, brow: 1 }); };
// HAI MẬP TIẾP CẬN
function hmApproach(t, tq, o = {}) {
  const walking = tq < T.hmStop, x = walking ? lerp(2750, 2330, seg(tq, 171.5, T.hmStop)) : 2330;
  const [lL, lR] = legsWalk(tq, walking, 20, 10);
  const crouch = ss(seg(tq, T.hmStop, T.hmStop + .8));
  const ext = ss(seg(tq, 178.6, 180.0)) * (1 - ss(seg(tq, 185.6, 186.2)));
  const P = A('HM', t, { x, face: -1, legL: lL, legR: lR, bob: walking ? -Math.abs(Math.sin(tq * 10)) * 6 : 0, lean: crouch * .22, sq: 1 - crouch * .1, sm: 1, look: [.5, .4],
    armR: tq > 175.2 && tq < 177.2 ? { h: [60, -150], bend: 30 } : { h: [lerp(30, 150, ext), lerp(140, 55, ext)], bend: 10 }, ...o });
  person(P); return P;
}
function gateTwo(t, tq, o = {}) {
  St.street(t, { pal: 'pm' }); gateCrowd(t, { kids: false });
  St.cart(3600, 900, 1, { t });
  person(A('NU', t, { x: o.nuX ?? 1950, look: [.5, -.55], brow: -.2, armR: { h: [16, 60], bend: 30, fist: true }, armL: { h: [10, 66], bend: -20, fist: true }, ...o.nu }));
  return hmApproach(t, tq, o.hm);
}
SH.g_approach = (t, tq) => { cam(2080, 640, 1.3); gateTwo(t, tq, { hm: t > 175 && t < 177.5 ? { sweat: tq } : {} }); };
SH.g_nu = (t, tq) => {
  const step = ss(seg(tq, 186.3, 186.7)), narrow = ss(seg(tq, 192.4, 193.2));
  cam(1945, 645, 3.0);
  gateTwo(t, tq, { nuX: 1950 - step * 34, nu: { look: t < 192 ? [.6, Math.sin(tq * 3) * .7] : [.7, -.4], lid: lerp(.15, .42, narrow), lower: narrow * .3, brow: lerp(-.2, -.8, narrow), sm: lerp(.1, -.3, narrow) } });
};
SH.g_hm = (t, tq) => {
  cam(2145, 585, 2.6);
  const panic = seg(tq, 188.2, 189.4);
  gateTwo(t, tq, { nuX: 1916, hm: { sweat: tq * 1.2, nerv: .3 + panic * .5, shades: panic * .5, look: [Math.sin(tq * 8) * .8, .2], brow: .9, sm: t > 189.6 ? .9 : -.5, mouth: t < 189.6 ? { o: 0, w: .6, sm: -.6 } : undefined, sq: .9 - (t > 189 && t < 189.3 ? .03 : 0) } });
};
SH.g_whip = (t, tq) => {
  const pan = eio(seg(t, 196.8, 197.2));
  cam(lerp(2090, 2990, pan), 600, 1.6);
  St.street(t, { pal: 'pm' }); St.cart(3600, 900, 1, { t });
  person(A('NU', t, { x: 1916, look: [.5, -.5], lid: .4, lower: .25, brow: -.8 }));
  hmApproach(t, tq, { face: t < 196.9 ? 1 : -1, x: 2330, lean: .05, sq: 1, armR: { h: [40, -110], bend: 50 }, look: [1, 0], sweat: tq, nerv: .4 });
  St.moto(BIKE, 900, 1, { col: '#9a6a4a', colS: '#7a4e34', old: true, t });
  const out = ss(seg(tq, T.gadgetOut, T.gadgetOut + .5));
  person(A('BG', t, { x: 2860, face: -1, holdR: out > .1 ? 'gadget' : undefined, propO: { screen: Math.floor(t * 10) % 2 ? '······' : '', beep: T.beep.some(b => t > b && t < b + .12) }, armR: { h: [lerp(20, 120, out), lerp(160, -60, out)], bend: 30 }, look: [-.3, -.4], brow: .6, sm: .8 }));
  if (pan > 0 && pan < 1) speedLines(t, 1 - Math.abs(pan - .5) * 2);
};
SH.g_gadget = (t, tq) => {
  reset(); screenRect('#4cc45e');
  for (let k = 0; k < 9; k++) { reset(); stroke([[0, k * 140 - (t * 40 % 140)], [1920, k * 140 - (t * 40 % 140) + 60]], 5, { line: '#34994a' }); }
  reset(); const roll = t < 200.0 ? String(Math.floor(hash(Math.floor(t * 12)) * 899999 + 100000)) : '123456';
  gadget(960, 640, 3.4, { screen: roll, beep: T.beep.some(b => t > b && t < b + .12) || (t > 200 && Math.floor(t * 6) % 2) });
  stroke([[260, 1200], [420, 1010]], 110, { line: '#2fae4e' }); stroke([[400, 1030], [640, 850]], 66, { line: C.BG.skin }); hand(650, 840, -.6, 70, C.BG.skin, { fist: true, lw: 7 });
  if (t > 200.0) otext('pw', 'MẬT KHẨU: 123456', 960, 140, { font: '800 64px "Baloo 2"', fill: '#fff', outlineW: 12 });
};
SH.g_nu3 = (t, tq) => { cam(1918, lerp(645, 650, seg(t, 201.8, 204)), lerp(3.0, 3.25, seg(t, 201.8, 204))); gateTwo(t, tq, { nuX: 1916, nu: { look: [.9, -.3], lid: .55, lower: .2, brow: -.3, mouth: { o: 0, w: .8, sm: -.1 } }, hm: { sweat: tq, nerv: .5 } }); };
SH.g_sign = (t, tq) => {
  cam(2070, 640, 1.3); gateTwo(t, tq, { nuX: 1916, nu: { look: [.8, -.4], lid: .45, lower: .25, brow: -.8, sm: -.3 }, hm: { sweat: tq * 1.3, nerv: .8, shades: .6, brow: .9, mouth: { o: .15, w: .7, sm: -.8 } } });
  reset(); const fl = Math.floor(t * 4) % 2;
  g.lineWidth = 26; g.strokeStyle = fl ? '#ff3a3a' : '#ffd23a'; g.strokeRect(13, 13, 1894, 1054);
  const u = seg(t, 204.2, 204.5), s = back(u, 2);
  if (u > 0) {
    push(); translate(960, 190); rotate(-.02); scale(s); shape(rr(-820, -150, 1640, 300, 40), { fill: '#ff3a3a', lw: 9 }); pop();
    if (s > .6) { otext('sign1', 'DẤU HIỆU LẠ:', 960, 120, { font: '800 84px "Baloo 2"', fill: '#ffd23a', outlineW: 12 }); otext('sign2', 'không biết tên mẹ, không biết mật khẩu!', 960, 240, { font: '800 64px "Baloo 2"', fill: '#fff', outlineW: 12 }); }
  }
};
// PHẢN ỨNG ĐÚNG
SH.r_shout = (t, tq) => {
  const sh = shakeAt(t, [T.shake1[0], T.shake2[0]], 16);
  cam(1915, 650, 3.0, sh, t);
  gateTwo(t, tq, { nuX: 1906, nu: { look: [.8, -.4], brow: -1, mk: 1.7, sm: -.2, armR: { h: [20, 70], bend: 20, fist: true }, armL: { h: [-10, 70], bend: -20, fist: true }, lean: -.05 }, hm: { nerv: 1, shades: .8, sweat: tq, brow: 1 } });
};
SH.r_run = (t, tq) => {
  cam(lerp(1950, 1600, ss(seg(t, 216, 220.8))), 600, 1.1);
  St.street(t, { pal: 'pm' }); gateCrowd(t, { kids: false }); St.cart(3600, 900, 1, { t });
  const turn = 216.3;
  if (t < turn) person(A('NU', t, { x: 1906, face: -1, lean: .1 }));
  else person(walker('NU', t, turn, 219.6, 1906, 1250, { run: true, hairSwing: Math.sin(tq * 18) * .3, look: [.5, 0], brow: -.6 }));
  const look = ss(seg(tq, 216.6, 217.4));
  hmApproach(t, tq, { look: [lerp(.5, -.9, look), 0], nerv: .7, shades: .8, sweat: tq, brow: 1, mouth: { o: .3, w: .6, sm: -.6 } });
};
const LANX = 760, GUAX = 1420;
SH.r_yard = (t, tq) => {
  const p1 = t < 224.4, p2 = t >= 224.4 && t < 228.2;
  if (p1) cam(1000, 560, 1.15); else if (p2) cam(880, 600, 1.7); else cam(1360, 520, 1.85);
  St.yard(t);
  const nx = t < 221.6 ? lerp(1700, 960, seg(tq, 220.8, 221.6)) : 960;
  const hug = ss(seg(tq, 224.4, 225.2));
  person(A('TEA', t, { x: LANX + hug * 70, look: [.4, .5], lean: hug * .28, sq: 1 - hug * .12, armR: { h: [lerp(10, 170, hug), lerp(150, 40, hug)], bend: 30 }, armL: { h: [lerp(-10, 120, hug), lerp(150, 70, hug)], bend: -20 }, sm: .8, brow: .4 }));
  const P = t < 221.6 ? walker('NU', t, 220.8, 221.6, 1700, 960, { run: true }) : A('NU', t, { x: nx, face: -1, look: [.5, -.4], nerv: t < 224 ? .25 : 0, brow: .7, armR: { h: [60, -20], bend: 40 }, happy: hug > .9 && !talk('NU', t).talking });
  person(P);
  const radio = ss(seg(tq, 228.3, 228.8));
  person(A('GUA', t, { x: GUAX, face: -1, look: [.3, 0], brow: -.4, holdR: radio > .3 ? 'radio' : undefined, propO: { led: Math.floor(t * 6) % 2 }, armR: { h: [lerp(10, 55, radio), lerp(158, -40, radio)], bend: 40 } }));
};
SH.r_check = (t, tq) => {
  cam(1100, 560, 1.05); St.yard(t);
  person(A('TEA', t, { x: LANX + 70, look: [.4, .5], lean: .28, sq: .88, armR: { h: [170, 40], bend: 30 }, armL: { h: [120, 70], bend: -20 }, sm: .8 }));
  person(A('NU', t, { x: 960, face: -1, look: [.5, -.4], happy: true, sm: 1 }));
  person(A('GUA', t, { x: GUAX, face: -1, holdR: 'radio', propO: { led: Math.floor(t * 6) % 2 }, armR: { h: [55, -40], bend: 40 } }));
  reset(); const items = ['Nói to', 'Quay vào trường', 'Tìm người tin cậy'];
  items.forEach((s, i) => { const st = 232.6 + i * .6, u = seg(t, st, st + .25); if (u <= 0) return; const y = 110 + i * 100, sc = back(u, 2); const w = chip('chk' + i, s, 1500, y, '#2f7fd8', { s: sc, font: '800 50px "Baloo 2"' }); push(); translate(1500 - w / 2 - 56, y); scale(sc); shape(ell(0, 0, 40, 40, 24), { fill: '#2fae4e', lw: 7 }); stroke([[-18, 0], [-5, 14], [20, -16]], 10, { line: '#fff' }); pop(); });
};
// RƯỢT ĐUỔI HÀI (nhạc hề)
SH.c_panic = (t, tq) => {
  cam(2300, 590, 1.8); St.street(t, { pal: 'pm' }); St.cart(3600, 900, 1, { t });
  const turn = tq >= 242.6, jump = Math.sin(seg(tq, 242.0, 242.5) * Math.PI);
  if (tq < 243.2) person(A('HM', t, { x: 2330, y: 900 - jump * 60, face: turn ? 1 : -1, shades: tq > 241.2 ? 1 : .8, eyeK: tq > 241.2 ? 1.3 : 1, pupil: 3, look: [Math.sin(tq * 9), 0], nerv: 1, sweat: tq * 1.5, brow: 1, mouth: { o: .5 + .3 * jump, w: .8, sm: -.8 }, sq: tq > 242.8 ? .88 : 1 - jump * .1, armR: { h: [100, -120 * jump], bend: 30 }, armL: { h: [60, -100 * jump], bend: -30 } }));
  else person(walker('HM', t, 243.2, 245, 2330, 2750, { run: true, nerv: 1, shades: 1, eyeK: 1.3, sweat: tq, mouth: { o: .6, w: .8, sm: -.8 } }));
};
SH.c_bike = (t, tq) => {
  cam(2960, 600, 1.7); St.street(t, { pal: 'pm' }); St.cart(3600, 900, 1, { t });
  const kick = T.kick.find(k => t > k && t < k + .45), ku = kick ? Math.sin(seg(t, kick, kick + .45) * Math.PI) : 0;
  St.moto(BIKE, 900, 1, { col: '#9a6a4a', colS: '#7a4e34', old: true, t, shake: kick ? 3 : 0, puff: kick ? 1 : .2 });
  person(A('BG', t, { x: 2820, face: 1, legR: [40, -110 * ku], armR: { h: [120, -10], bend: 20, fist: true }, armL: { h: [100, 0], bend: -20, fist: true }, nerv: .8, look: [-.8, 0], brow: 1, sweat: tq }));
};
const SLIP = T.slipStep, LAND = T.slipLand;
function hmSlip(t, tq) {
  if (tq < SLIP) return walker('HM', t, 248.4, SLIP, 2300, 2600, { run: true, nerv: 1, shades: 1, eyeK: 1.3, sweat: tq });
  if (tq < LAND) { const u = seg(tq, SLIP, LAND), x = lerp(2600, 2860, eo(u)); return A('HM', t, { x, y: 900 - Math.sin(u * Math.PI) * 120, lean: -lerp(.1, 1.1, u), legL: [80 + Math.sin(tq * 30) * 30, -90], legR: [-40, -40 + Math.sin(tq * 30 + 1) * 30], armR: { h: [120 * Math.cos(tq * 20), -120 * Math.sin(tq * 20)], bend: 20 }, armL: { h: [-120 * Math.cos(tq * 20), -120], bend: -20 }, shades: 1, eyeK: 1.4, pupil: 2.5, mk: 1.6, brow: 1 }); }
  const dz = tq > 255 ? 0 : 1;
  return A('HM', t, { x: 2880, y: 900 + C.HM.leg - 18, sit: true, legL: [40, -60], legR: [60, -70], sq: landSq(t, LAND), shades: .9, closed: dz && tq > 252.4, headTilt: Math.sin(tq * 4) * .15, armR: { h: [80, 60], bend: 20 }, armL: { h: [-60, 100], bend: -20 } });
}
SH.c_slip = (t, tq) => {
  cam(lerp(2520, 2760, ss(seg(t, 248.4, 252))), 620, 1.15); St.street(t, { pal: 'pm' }); St.cart(3600, 900, 1, { t });
  St.moto(BIKE, 900, 1, { col: '#9a6a4a', colS: '#7a4e34', old: true, t });
  person(A('BG', t, { x: 3100, face: -1, nerv: .6, eyeK: 1.2, look: [-.9, 0], brow: 1, mouth: { o: .4, w: .7, sm: -.6 } }));
  if (t < SLIP) St.peel(2600, 902, 1); else { const [x, y] = arcPos(t, SLIP, SLIP + 1.2, [2600, 902], [2380, 902], 300); St.peel(x, y, 1, t * 10); }
  person(hmSlip(t, tq));
  if (t > LAND + .3) { reset(); cam(lerp(2520, 2760, 1), 620, 1.15); stars(2930, 520, t); }
};
SH.c_lu = (t, tq) => {
  cam(2800, 620, 1.35); St.street(t, { pal: 'pm' }); St.cart(3600, 900, 1, { t });
  St.moto(BIKE, 900, 1, { col: '#9a6a4a', colS: '#7a4e34', old: true, t });
  const up = tq > 256.4, flee = tq > 257.4, bite = tq >= T.luBite, off = tq >= T.sandalOff;
  let hm;
  if (!up) hm = hmSlip(t, tq);
  else if (!flee) hm = A('HM', t, { x: 2880, face: 1, shades: .9, eyeK: 1.3, look: [1, 0], nerv: 1, brow: 1, mouth: { o: .7, w: .8, sm: -.8 } });
  else if (!off) { const tug = Math.sin(tq * 14) * 12; hm = A('HM', t, { x: bite ? 2780 + tug : lerp(2880, 2780, seg(tq, 257.4, 258)), face: -1, legL: legsWalk(tq, true, 40, 22)[0], legR: [40, -30], lean: .35, nerv: 1, shades: 1, eyeK: 1.3, sweat: tq, armR: { h: [140, -40], bend: 20 }, armL: { h: [120, -80], bend: -20 }, mouth: { o: .7, w: .8, sm: -.8 } }); }
  else { const u = seg(tq, T.sandalOff, T.sandalOff + .6); hm = A('HM', t, { x: lerp(2780, 2620, eo(u)), face: -1, lean: lerp(.6, .1, u), legR: [40, -60], nerv: 1, shades: 1, eyeK: 1.3, mouth: { o: .5, w: .8, sm: -.8 }, armR: { h: [150, -60], bend: 20 }, armL: { h: [130, -90], bend: -20 } }); }
  person(hm);
  const lx = tq < T.luBite ? lerp(3500, hm.x + 120, seg(tq, T.luIn, T.luBite)) : (off ? lerp(hm.x + 160, hm.x + 260, seg(tq, T.sandalOff, T.sandalOff + .4)) : hm.x + 125 + Math.sin(tq * 14) * 10);
  dog({ x: lx, y: 900, s: .9, face: -1, t, run: tq < T.luBite ? tq * 2.4 : null, bite: bite && !off, bark: (!bite && Math.floor(tq * 3) % 2 ? .8 : 0) + (off ? .6 : 0), headA: bite && !off ? .25 : 0, wagF: 22, sq: off ? landSq(t, T.sandalOff) : 1 });
  if (off) { const [x, y] = arcPos(t, T.sandalOff, T.sandalOff + 1.2, [hm.x + 60, 860], [3150, 905], 380); St.sandal(x, y, t > T.sandalOff + 1.2 ? 0 : t * 12); }
  person(A('BG', t, { x: 3130, face: -1, nerv: .6, look: [-.9, 0], brow: 1, mouth: { o: .3, w: .7, sm: -.6 } }));
};
SH.c_b4 = (t, tq) => {
  const close = t > 266.4;
  if (close) cam(3430, 500, 2.0); else cam(3200, 590, 1.25);
  St.street(t, { pal: 'pm' });
  const cx = lerp(3700, 3260, eo(seg(tq, 262.6, T.cartStop)));
  const lurch = seg(tq, 263.7, T.cartStop), bonk = tq >= T.cartStop;
  St.moto(BIKE + (bonk ? 70 : lurch * 70), 900, 1, { col: '#9a6a4a', colS: '#7a4e34', old: true, t, shake: bonk && tq < T.cartStop + .4 ? 6 : 0, puff: 1 });
  person(A('BG', t, { x: BIKE + (bonk ? 70 : lurch * 70) - 10, y: 750 + C.BG.leg, face: 1, sit: true, lean: bonk ? .35 * landSq(t, T.cartStop) : 0, armR: { h: [130, 30], bend: 20, fist: true }, nerv: 1, eyeK: 1.3, mouth: { o: .6, w: .7, sm: -.8 }, brow: 1 }));
  person(A('HM', t, { x: 2620, face: 1, nerv: .8, shades: 1, look: [1, 0], brow: 1, mouth: { o: .4, w: .8, sm: -.8 } }));
  St.cart(cx, 900, 1, { t, face: 1 });
  const up = ss(seg(tq, T.broomUp - .3, T.broomUp)), sw = Math.sin(tq * 6) * .15 * up;
  person(A('B4', t, { x: cx + 230, face: -1, look: [1, 0], brow: -1, lid: .2, mk: 1.4, holdR: 'broom', propO: { ra: lerp(-1.2, -2.4 + sw, up) }, armR: { h: [lerp(60, 70, up), lerp(60, -150, up)], bend: 30 }, armL: { h: [lerp(100, 40, up), lerp(70, 80, up)], bend: -20 } }));
  if (bonk && !close) { reset(); burst(1100, 260, 'BỊCH!', back(seg(t, T.cartStop, T.cartStop + .15), 2) * (1 - seg(t, T.cartStop + .8, T.cartStop + 1)) * .6, '#ffd23a', .08, 'bich'); }
};
SH.c_hold = (t, tq) => {
  cam(2700, 600, .95); St.street(t, { pal: 'pm' });
  St.moto(BIKE + 70, 900, 1, { col: '#9a6a4a', colS: '#7a4e34', old: true, t }); St.cart(3260, 900, 1, { t });
  person(A('TEA', t, { x: 1800, face: 1, look: [1, 0], armR: { h: [80, 60], bend: 30 } }));
  person(A('NU', t, { x: 1880, face: 1, look: [1, -.2] }));
  person(A('A0', t, { x: 2250, face: 1, look: [1, 0], brow: -.6 }));
  const roll = ss(seg(tq, 270.8, 271.4)) * (1 - ss(seg(tq, 274.5, 275.2)));
  person(A('PAR', t, { x: 2380, face: 1, look: [1, 0], brow: -1, armR: { h: [60, lerp(150, -110, roll)], bend: 40, fist: true }, armL: { h: [100, 40], bend: -20 } }));
  person(A('HM', t, { x: 2660, face: -1, nerv: .7, shades: .8, sweat: tq, brow: 1, armL: { h: [-80, 40], bend: -10 }, mouth: { o: .2, w: .7, sm: -.6 } }));
  person(A('XO1', t, { x: 2770, face: -1, look: [-.5, 0], armR: { h: [90, 30], bend: 20, fist: true }, armL: { h: [80, 50], bend: -20, fist: true } }));
  person(A('BG', t, { x: 3010, face: -1, nerv: .7, sweat: tq, brow: 1, mouth: { o: .2, w: .7, sm: -.6 } }));
  person(A('XO2', t, { x: 3130, face: -1, look: [-.5, 0], armR: { h: [100, 40], bend: 20, fist: true } }));
  const step = ss(seg(tq, 272.4, 273.2));
  person(A('B4', t, { x: lerp(2900, 2500, step), face: step > .5 ? -1 : 1, legL: legsWalk(tq, step > 0 && step < 1)[0], legR: legsWalk(tq, step > 0 && step < 1)[1], look: [1, -.1], brow: -.8, holdL: 'broom', propO: { ra: -1.3 }, armR: { h: [lerp(10, 130, step), lerp(150, -90, step)], bend: 30 }, armL: { h: [60, 80], bend: -20 } }));
  dog({ x: 2560, y: 900, s: .8, face: 1, t, sit: true, bark: Math.floor(tq * 2) % 3 === 0 ? .6 : 0, look: [.6, -.3] });
};
// QUÂN TRIỀU ĐÌNH
function policeScene(t, tq, o = {}) {
  St.street(t, { pal: 'pm' }); St.moto(BIKE + 70, 900, 1, { col: '#9a6a4a', colS: '#7a4e34', old: true, t }); St.cart(3260, 900, 1, { t });
  const bx = lerp(-400, 2050, eo(seg(tq, 280, T.policeStop)));
  St.moto(bx, 900, 1, { col: '#f2f2f2', colS: '#c8ccd4', police: true, t, wheel: tq * 8 });
  const off = ss(seg(tq, T.policeStop + .4, T.policeStop + 1.2));
  if (off < 1) person(A('QTD', t, { x: bx - 20, y: lerp(750 + C.QTD.leg, 900, off), sit: off < .5, armR: { h: [110, 40], bend: 20, fist: true } }));
  else person(A('QTD', t, { x: o.qx ?? 2250, face: o.qf ?? 1, look: [.6, 0], lid: .25, ...o.qtd }));
  person(A('TEA', t, { x: 1760, face: 1, look: [1, 0] })); person(A('NU', t, { x: 1840, face: 1, look: [1, -.2], ...o.nu }));
  if (!o.hmLed) person(A('HM', t, { x: 2660, face: -1, nerv: .5, shades: .8, sweat: tq, brow: 1, mouth: { o: 0, w: .7, sm: -.6 } }));
  person(A('XO1', t, { x: 2770, face: -1 })); person(A('BG', t, { x: 3010, face: -1, nerv: .5, brow: 1 })); person(A('XO2', t, { x: 3130, face: -1 }));
  person(A('B4', t, { x: 2480, face: 1, holdL: 'broom', propO: { ra: -1.3 }, armL: { h: [60, 80], bend: -20 }, sm: .6, look: [-.4, 0] }));
  person(A('PAR', t, { x: 2370, face: 1, look: [-.5, 0] }));
}
SH.p_arrive = (t, tq) => { cam(lerp(1900, 2250, ss(seg(t, 280, 284))), 600, 1.0); policeScene(t, tq); };
SH.p_speech = (t, tq) => { cam(2275, 510, 1.9); policeScene(t, tq, { qtd: { armR: { h: [110, -20 + Math.sin(tq * 3) * 20], bend: 40 }, brow: -.3, sm: .5 } }); };
SH.p_led = (t, tq) => {
  cam(lerp(2420, 2380, seg(t, 293.4, 298)), 560, lerp(1.45, 1.8, ss(seg(t, 293.4, 298))));
  policeScene(t, tq, { hmLed: true, qx: lerp(2560, 2300, seg(tq, 293.4, 296)), qf: -1, qtd: t > 296.2 ? { lid: .48, look: [-.9, 0], sm: -.1, armR: { h: [120, 30], bend: 20, fist: true } } : { armR: { h: [120, 30], bend: 20, fist: true } } });
  const hx = lerp(2440, 2180, seg(tq, 293.4, 296)), walking = tq < 296;
  person(A('HM', t, { x: hx, face: -1, legL: legsWalk(tq, walking, 14, 8)[0], legR: legsWalk(tq, walking, 14, 8)[1], headTilt: t > 293.5 && t < 296 ? -.25 : 0, shades: .4, sweat: tq, brow: .9, mk: 1.3, look: t < 296 ? [-1, 0] : [1, 0], armL: { h: [40, 80], bend: -20 } }));
};
// BA TỚI
SH.d_arrive = (t, tq) => {
  cam(1880, 600, 1.2); St.street(t, { pal: 'pm' }); St.cart(3260, 900, 1, { t });
  person(A('TEA', t, { x: 2120, face: -1 })); person(A('NU', t, { x: 2010, face: -1, look: [.6, -.2], lid: .3 }));
  person(A('B4', t, { x: 2280, face: -1, holdR: 'broom', propO: { ra: -1.2 }, armR: { h: [40, 60], bend: 30 } }));
  const P = tq < 299.6 ? walker('DAD', t, 298, 299.6, 1150, 1810, { run: true, sweat: tq, helmet: '#ffd23a' }) : A('DAD', t, { x: 1810, sweat: tq, helmet: '#ffd23a', lean: .12, look: [.5, .3], armR: { h: [60, -40 + Math.sin(tq * 12) * 10], bend: 30 }, sm: .9 });
  person(P);
};
SH.d_two = (t, tq) => {
  const sai = t >= T.sai && t < T.sai + .5;
  cam(1960, 620, 1.65, sai ? 12 * (1 - seg(t, T.sai, T.sai + .5)) : 0, t);
  St.street(t, { pal: 'pm' }); St.cart(3260, 900, 1, { t });
  const lean = ss(seg(tq, T.whisper2[0] - .3, T.whisper2[0] + .2)) * (1 - ss(seg(tq, T.whisper2[1], T.whisper2[1] + .3)));
  person(A('DAD', t, { x: 1840 + lean * 40, helmet: '#ffd23a', sweat: tq * .6, lean: lean * .42, sq: 1 - lean * .12, look: [.5, .45], brow: t > 304 && t < 308 ? .8 : 0, sm: .9, armR: t > 304.2 && t < 306.6 ? { h: [30, -170], bend: 40 } : { h: [lerp(10, 110, lean), lerp(160, 40, lean)], bend: 20 }, armL: { h: [lerp(-10, 60, lean), 140], bend: -10 } }));
  const akimbo = { armR: { h: [-30, 62], bend: 50 }, armL: { h: [-10, 64], bend: -50 } };
  person(A('NU', t, { x: 2010, face: -1, look: [.6, -.4], lid: .32, brow: t < 308 ? -.6 : .2, ...(t < 309 ? akimbo : {}), happy: lean > .5 && !talk('NU', t).talking, sm: t > 309 ? 1 : .1 }));
  person(A('TEA', t, { x: 2150, face: -1, look: [.6, 0], mk: sai ? 1.6 : 1, brow: sai ? -1 : 0 }));
  person(A('B4', t, { x: 2280, face: -1, look: [.6, 0], mk: sai ? 1.6 : 1, brow: sai ? -1 : 0, holdR: 'broom', propO: { ra: sai ? -2.3 : -1.2 }, armR: { h: [sai ? 70 : 40, sai ? -140 : 60], bend: 30 } }));
  reset(); if (t >= T.sai) { const s = back(seg(t, T.sai, T.sai + .2), 2.5) * (1 - seg(t, T.sai + 1.6, T.sai + 1.8)); if (s > 0) { push(); translate(1300, 220); rotate(.06); scale(s); shape(rr(-190, -100, 380, 200, 40), { fill: '#ff3a3a', lw: 9 }); pop(); if (s > .6) otext('sai', 'SAI!', 1300, 236, { font: `800 ${Math.round(150 * s)}px "Baloo 2"`, fill: '#fff', outlineW: 14, pass: true }); } }
  reset(); glowBubble(960, 230, seg(t, T.whisper2[0], T.whisper2[1] + .4), t, 'MẬT KHẨU ĐÚNG!');
};
SH.home = (t, tq) => {
  const dx = lerp(200, 2300, seg(tq, 311.8, 320)), nx = dx + 200;
  cam(dx + 280, 560, .92); St.alley(t, { sunset: true });
  const [lL, lR] = legsWalk(tq, true);
  person(A('DAD', t, { x: dx, legL: lL, legR: lR, bob: -Math.abs(Math.sin(tq * 12)) * 5, armR: { h: [70, 125], bend: 10 }, look: [.4, .3], sm: 1, helmet: '#ffd23a' }));
  const [nL, nR] = legsWalk(tq + .2, true, 18, 14);
  person(A('NU', t, { x: nx, legL: nL, legR: nR, bob: -Math.abs(Math.sin(tq * 14)) * 6, armL: { h: [-60, -30], bend: -20 }, look: [-.3, -.4], sm: 1, happy: Math.floor(tq / 2) % 2 === 0, hairSwing: Math.sin(tq * 14) * .15 }));
  dog({ x: dx - 180, y: 900, s: .8, face: 1, t, run: tq * 2, wagF: 18 });
};
// BÀI HỌC
function findWord(id, w, fb) { const ws = WORDS[id]; if (!ws) return fb; const n = s => s.toLowerCase().replace(/[^\p{L}\p{N}]/gu, ''); const hit = ws.find(x => n(x.w) === n(w) && x.t0 >= fb - 2.5); return hit ? Math.min(Math.max(hit.t0, fb - 2.5), fb + 2.5) : fb; }
function lessonCard(t, tq, o) {
  reset(); St.paper(t, o.bg);
  reset(); person(A(o.who, t, { x: 250, y: 1010, s: 1.08 * (o.who === 'NU' ? 1.4 : 1), look: [.5, -.2], sm: .9, armR: { h: [130, -60 + Math.sin(tq * 3) * 20], bend: 40 }, ...(o.pose || {}) }));
  reset(); push(); translate(1090, 120); scale(back(seg(t, o.t0, o.t0 + .3), 2)); shape(rr(-560, -62, 1120, 124, 34), { fill: o.col, lw: 8 }); pop();
  if (t > o.t0 + .15) otext(o.id + 't', o.title, 1090, 128, { font: '800 72px "Baloo 2"', fill: '#fff', outlineW: 12 });
  o.items.forEach((it, i) => {
    const st = o.times[i]; if (t < st) return; const u = seg(t, st, st + .25), y = 300 + i * 225;
    push(); translate(1110, y); scale(back(u, 1.8)); shape(rr(-640, -92, 1280, 184, 30), { fill: '#fff', lw: 7 }); pop();
    push(); translate(540, y); scale(back(u, 2)); shape(ell(0, 0, 50, 50, 26), { fill: o.col, lw: 7 }); pop();
    if (u > .5) { otext(o.id + i + 'n', o.mark ? o.mark : String(i + 1), 540, y + 6, { font: '800 64px "Baloo 2"', fill: '#fff', outlineW: 0, noRead: true }); it.forEach((ln, k) => otext(o.id + i + '_' + k, ln, 620, y + 6 + (k - (it.length - 1) / 2) * 62, { font: '800 50px "Baloo 2"', fill: INK, outlineW: 0, align: 'left' })); }
  });
}
SH.card1 = (t, tq) => lessonCard(t, tq, { id: 'c1', who: 'NU', t0: 320.2, title: '3 ĐIỀU CẦN NHỚ', col: '#ff5fa2', bg: '#fff3d6',
  times: [VO.L37 + findWord('L37', 'Một', 1.9), VO.L37 + findWord('L37', 'Hai', 5.4), VO.L37 + findWord('L37', 'Ba', 9.4)],
  items: [['Chỉ đi với người ba mẹ đã dặn trước.'], ['Ai xưng "quen ba mẹ" mà không nói được', 'mật khẩu thì KHÔNG ĐI.'], ['Nói to, quay vào trường,', 'tìm cô giáo hoặc chú bảo vệ.']] });
SH.card2 = (t, tq) => lessonCard(t, tq, { id: 'c2', who: 'MOM', t0: 338.6, title: 'BA MẸ NÊN DẠY CON', col: '#ff8a3a', bg: '#e9f6ff', mark: '•',
  times: [VO.L38 + findWord('L38', 'đặt', 2.0), VO.L38 + findWord('L38', 'Báo', 4.4), VO.L38 + findWord('L38', 'Đón', 6.8)],
  items: [['Đặt một MẬT KHẨU GIA ĐÌNH dễ nhớ,', 'chỉ người nhà biết.'], ['Báo trước cho con và cô giáo', 'AI SẼ ĐÓN.'], ['Đón trễ thì gọi cho trường,', 'đừng nhờ người con không quen.']] });
SH.card3 = (t, tq) => {
  reset(); St.paper(t, '#eafff4');
  reset(); const sal = ss(seg(tq, 352.8, 353.3));
  person(A('QTD', t, { x: 260, y: 1010, s: 1.1, look: [.5, -.1], sm: .8, armR: { h: [lerp(10, 70, sal), lerp(160, -150, sal)], bend: 60 } }));
  reset(); push(); translate(1090, 130); scale(back(seg(t, 352.6, 352.9), 2)); shape(rr(-600, -62, 1200, 124, 34), { fill: '#2e7d4f', lw: 8 }); pop();
  if (t > 352.75) otext('c3t', 'Gặp tình huống nghi vấn, gọi:', 1090, 138, { font: '800 64px "Baloo 2"', fill: '#fff', outlineW: 12 });
  [['113', 'Công an', '#e8322a', 353.6], ['111', 'Tổng đài bảo vệ trẻ em', '#2f7fd8', VO.L39 + findWord('L39', 'Tổng', 3.4)]].forEach(([n, l, col, st], i) => {
    if (t < st) return; const u = seg(t, st, st + .3), x = 780 + i * 640;
    push(); translate(x, 520); scale(back(u, 2)); shape(rr(-270, -200, 540, 400, 50), { fill: col, lw: 9 }); pop();
    if (u > .5) { otext('n' + n, n, x, 470, { font: '800 210px "Baloo 2"', fill: '#fff', outlineW: 16 }); otext('l' + n, l, x, 650, { font: '800 44px "Baloo 2"', fill: '#fff', outlineW: 8 }); }
  });
  const e = seg(t, VO.L39 + 5.8, VO.L39 + 6.2);
  if (e > 0) { reset(); g.globalAlpha = e; otext('bye', 'Hẹn gặp lại ở tập sau của Xóm Cảnh Giác!', 1090, 860, { font: '800 56px "Baloo 2"', fill: '#2e7d4f', outlineW: 0 }); g.globalAlpha = 1; }
};
SH.end = (t, tq) => {
  reset(); screenRect('#5ab8ff'); reset(); St.paper(0, '#fff3d6'); reset(); screenRect('#ffd9a8', .5);
  reset(); const lx = t < 363.9 ? lerp(-300, 760, seg(tq, 363.0, 363.9)) : 760;
  dog({ x: lx, y: 980, s: 1.6, t, run: t < 363.9 ? tq * 2.4 : null, sit: t > 364, bark: t > T.gau && t < T.gau + .5 ? 1 : 0, wagF: 18 });
  reset(); if (t > T.gau) burst(1180, 520, 'GÂU!', back(seg(t, T.gau, T.gau + .2), 2) * (1 - seg(t, T.gau + 1.2, T.gau + 1.4)) * .8, '#ff7a3a', -.1, 'gau2');
  const e = seg(t, 364.6, 365.0);
  if (e > 0) { reset(); g.globalAlpha = e; otext('xcg', 'XÓM CẢNH GIÁC', 1290, 240, { font: '800 96px "Baloo 2"', fill: '#2f7fd8', outlineW: 14 }); chip('next', 'Tập sau: Kẹo và chú chó con', 1290, 400, '#ff5fa2', { font: '800 60px "Baloo 2"', h: 96 }); otext('disc2', 'Phim hoạt hình mô phỏng nhằm mục đích cảnh báo. Gặp tình huống nghi vấn, gọi 113.', 960, 1030, { font: '800 34px "Baloo 2"', fill: INK, outlineW: 0 }); g.globalAlpha = 1; }
};

// ———————————————— phụ đề ————————————————
const SUBS = (() => {
  const out = [], ids = Object.keys(VO).sort((a, b) => VO[a] - VO[b]);
  ids.forEach((id, n) => {
    if (id === 'L35b' || NO_BURN.has(id)) return;
    const L = LINE[id], who = id === 'L35' ? 'CHORUS' : L.who, d = vdur(id), t0 = VO[id];
    const parts = L.text.length > 62 ? L.text.match(/[^.!?]+[.!?…]*\s*/g).map(s => s.trim()).filter(Boolean) : [L.text];
    const tot = parts.reduce((s, p) => s + p.length, 0); let acc = 0;
    const next = ids.slice(n + 1).map(i => VO[i]).find(v => v > t0 + .01) ?? DUR;
    parts.forEach((p, k) => {
      const a = t0 + d * acc / tot; acc += p.length; const b = t0 + d * acc / tot;
      let e = k === parts.length - 1 ? Math.max(b + .35, a + .9 + p.length / 17, a + 1.8) : b;
      if (k === parts.length - 1) e = Math.min(e, Math.max(next - .05, b + .2));
      out.push({ t0: +a.toFixed(3), t1: +e.toFixed(3), who, text: p, id });
    });
  });
  return out;
})();
function wrapSub(s, max = 1250) { g.font = '800 50px "Baloo 2"'; if (g.measureText(s).width <= max) return [s]; const w = s.split(' '); let best = [s]; for (let i = 1; i < w.length; i++) { const a = w.slice(0, i).join(' '), b = w.slice(i).join(' '); const m = Math.max(g.measureText(a).width, g.measureText(b).width); if (!best.m || m < best.m) { best = [a, b]; best.m = m; } } return best; }
function subs(t) {
  const act = SUBS.filter(s => t >= s.t0 && t < s.t1).slice(-2);
  let y = H - 86;
  for (let i = act.length - 1; i >= 0; i--) {
    const s = act[i], a = i === act.length - 1 ? 1 : .7, lines = wrapSub(s.text), [nm, col] = WHO[s.who] || ['?', '#888'];
    const pp = back(seg(t, s.t0, s.t0 + .12), 2);
    reset(); g.font = '800 50px "Baloo 2"'; const tw = Math.max(...lines.map(l => g.measureText(l).width)); g.font = '800 28px "Baloo 2"'; const nw = g.measureText(nm).width + 36;
    const total = nw + 22 + tw, x0 = (W - total) / 2, y0 = y - (lines.length - 1) * 64;
    g.globalAlpha = a;
    push(); translate(x0 + nw / 2, y0 - 4); scale(pp); translate(-nw / 2, 0); shape(rr(0, -24, nw, 48, 16), { fill: col, lw: 5 }); text(nm, nw / 2, 2, { font: '800 28px "Baloo 2"', fill: '#fff' }); pop();
    lines.forEach((l, k) => { reset(); text(l, x0 + nw + 22, y0 + k * 64, { font: '800 50px "Baloo 2"', fill: '#fff', align: 'left', outlineW: 11 }); });
    g.globalAlpha = 1; y = y0 - 82;
  }
}
// —— chuyển cảnh xoáy (màu mật khẩu) ——
function wipe(t) {
  for (const tc of WIPES) {
    const d = t - tc; if (Math.abs(d) >= .36) continue;
    const u = 1 - Math.abs(d) / .36, R = ss(u) * 1250;
    reset(); push(); translate(960, 540); rotate(t * 7);
    shape(ell(0, 0, R, R, 60), { fill: GLOW, lw: 9 });
    for (let k = 0; k < 4; k++) { rotate(TAU / 4); const p = []; for (let i = 0; i <= 24; i++) { const r = i / 24 * R, a = i / 24 * 2.6; p.push([Math.cos(a) * r, Math.sin(a) * r]); } stroke(p, 22, { line: '#2fbf9a' }); }
    shape(ell(0, 0, R * .16, R * .16, 24), { fill: '#eafff8', lw: 6 });
    pop();
  }
}

// ———————————————— render ————————————————
function render(t) {
  TX = []; frame(t); reset(); screenRect('#000');
  const [, , name] = shotAt(t);
  SH[name](t, q(t));
  wipe(t);
  subs(t);
}

// ———————————————— sự kiện âm thanh ————————————————
function events() {
  const ev = [], add = (type, t, o = {}) => ev.push({ type, t: +t.toFixed(3), ...o });
  for (const [id, t0] of Object.entries(VO)) add('vo', t0, { id, who: LINE[id].who });
  for (const [t0, name, bpm] of CUES) add('cue', t0, { name, bpm });
  for (const [a, b, w] of AMB) add('amb', a, { w, d: b - a });
  for (const tc of WIPES) add('swirl', tc - .3);
  // hook
  for (let k = 0, x = .4; x < 12; k++) { add('heart', x, { v: .6 + x / 20 }); x += lerp(1.0, .45, x / 12); }
  add('whoosh', 4.6, { v: .6 }); add('hit', 12.0);
  // nhạc hiệu
  add('boing', T.logo); add('bark', T.luBark, { v: 1.2 }); add('pop', T.epi);
  for (let x = 20.2; x < 27; x += .22) add('step', x, { v: .35 });
  // bếp
  add('slurp', 39.0); add('slurp', 41.4); add('shimmer', T.whisperGlow[0]); add('ting', 64.0); add('whip', 68.2); add('gulp', T.gulpDad);
  for (let x = 75; x < 89.6; x += .42) add('step', x, { v: .4 });
  add('bark', 86.0, { v: .6 });
  // bọn gian
  add('peelOpen', 92.0); add('chew', 93.5); add('chew', 98.0); add('tic', 107.3); add('tic', 107.9); add('gulp', 108.2); add('clap', T.clap);
  add('whoosh', T.peelToss, { v: .5 }); add('splat', T.peelLand); add('kazoo', T.peelLand + .35);
  add('pour', 128.6); add('growl', 130.0, { d: 1.4 });
  for (let x = 133.2; x < 149.8; x += .25) add('tick', x, { v: .3 }); add('snore', 136.0, { d: 10 });
  // tan trường
  add('bell', T.bell, { d: 3.0 }); add('creak', T.gateOpen);
  for (const h of T.horn) add('horn', h);
  [166.6, 167.6, 168.6].forEach(x => add('tick', x, { v: .9 }));
  for (let x = 171.6; x < T.hmStop; x += .4) add('stepHeavy', x);
  add('creak', T.hmStop + .2, { v: .6 }); add('gulp', 189.0); add('tic', 188.4);
  add('whip', 196.8); add('boing', T.gadgetOut + .2, { v: .7 }); for (const b of T.beep) add('beep', b); add('buzz', 200.0);
  add('alarm', 204.1);
  add('shake', T.shake1[0]); add('shake', T.shake2[0]);
  for (let x = 216.4; x < 219.6; x += .2) add('step', x, { v: .5 }); for (let x = 220.8; x < 221.6; x += .2) add('step', x, { v: .5 });
  add('radio', 228.4); add('radio', 231.9, { v: .7 });
  [232.6, 233.2, 233.8].forEach(x => add('pop', x));
  // rượt
  add('jump', 242.0); add('whoosh', 243.2, { v: .5 }); for (let x = 243.3; x < 245; x += .17) add('stepHeavy', x, { v: .6 });
  for (const k of T.kick) { add('kick', k); add('putt', k + .1); }
  for (let x = 248.5; x < SLIP; x += .17) add('stepHeavy', x, { v: .6 });
  add('slide', SLIP, { d: LAND - SLIP }); add('thud', LAND); add('twinkle', LAND + .3, { d: 2.6 });
  add('bark', 255.8); add('bark', 256.5); add('bark', 257.2); add('growl', 258.1, { d: 1.9 }); add('rip', T.sandalOff); add('boing', T.sandalOff + .05, { v: .6 }); add('thud', T.sandalOff + 1.2, { v: .4 });
  add('roll', 262.6, { d: 1.4 }); add('putt', 263.6); add('bonk', T.cartStop); add('swish', T.broomUp); add('swish', 265.2); add('swish', 266.0);
  add('gasp', 270.6); add('bark', 274.0, { v: .5 }); add('bark', 276.5, { v: .5 });
  // Quân Triều Đình
  add('siren', T.siren, { d: 5.0 }); add('brake', T.policeStop - .3); add('stepHeavy', T.policeStop + .8, { v: .5 });
  for (let x = 298.1; x < 299.6; x += .2) add('step', x, { v: .5 });
  add('stab', T.sai); add('shimmer', T.whisper2[0]); add('aww', T.whisper2[0] + .6);
  for (let x = 312; x < 319.8; x += .42) add('step', x, { v: .35 });
  // bài học
  for (const s of ['card1', 'card2', 'card3']) { const sh = SHOTS.find(x => x[2] === s); add('pop', sh[0] + .2); }
  add('bark', T.gau, { v: 1.2 }); add('pop', 364.6);
  return ev.sort((a, b) => a.t - b.t);
}

window.render = render; window.DUR = DUR; window.EV = events(); window.SUBS = SUBS;
window.TEXTS = t => { render(t); return TX.slice(); };
for (const f of ['800 50px "Baloo 2"', '400 60px VT323']) await document.fonts.load(f);
render(parseFloat(new URLSearchParams(location.search).get('t') ?? '30'));
window.READY = true;
