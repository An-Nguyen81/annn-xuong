// sets.js — bối cảnh + đạo cụ lớn. Mặt đất nhân vật đứng ở y = 900 (toạ độ thế giới).
import { clamp, lerp, hash, TAU } from '/core/lib.js';
import { INK, push, pop, translate, rotate, scale, shape, fillOnly, stroke, ell, arc, spline, rr, rect, noodle, quad, dot, text, bands } from './toon.js';

export const GLOW = '#7cf5d2';   // màu phát sáng duy nhất: mật khẩu gia đình
const box = (x, y, w, h, fill, o = {}) => shape(rect(x, y, w, h), { fill, lw: o.lw ?? 6, boil: o.boil ?? .6, shade: o.shade });

// —— đạo cụ lớn ——
export function moto(x, y, s = 1, { face = 1, col = '#3d6bd8', colS = '#2a4ea8', old = false, wheel = 0, puff = 0, t = 0, police = false, shake = 0 } = {}) {
  push(); translate(x + (shake ? Math.sin(t * 60) * shake : 0), y); scale(s * face, s);
  for (const wx of [-110, 112]) { push(); translate(wx, -46); shape(ell(0, 0, 46, 46, 30), { fill: '#2b2440', lw: 7, shade: () => fillOnly(ell(0, 0, 24, 24, 20), '#b8b8c4', { boil: .2 }) }); rotate(wheel); for (let k = 0; k < 3; k++) { rotate(TAU / 3); stroke([[0, 0], [22, 0]], 4); } pop(); }
  shape(spline([[-150, -96], [-60, -128], [40, -110], [96, -150], [120, -100], [60, -60], [-40, -54], [-140, -60]]), { fill: col, lw: 7, shade: () => { fillOnly(rect(-200, -80, 400, 40), colS, { boil: .3 }); if (old) { fillOnly(rr(-40, -110, 30, 22, 3), '#c8b48a', { boil: .3 }); fillOnly(ell(60, -96, 14, 10, 10), '#8a4a2a', { boil: .3 }); } } });
  shape(rr(-120, -150, 150, 30, 14), { fill: '#2b2440', lw: 6 });   // yên
  stroke([[96, -150], [80, -230]], 8); stroke([[60, -232], [108, -228]], 8);   // cổ + ghi đông
  shape(ell(118, -170, 18, 20, 14), { fill: police ? '#fff6c0' : '#fff6c0', lw: 5 });
  stroke([[-150, -70], [-200, -64]], 9, { line: '#8a8a96' });   // ống pô
  if (police) { shape(rr(-150, -270, 26, 110, 5), { fill: '#d8d8e0', lw: 5 }); const on = Math.floor(t * 8) % 2; shape(rr(-162, -296, 50, 26, 6), { fill: on ? '#ff3a3a' : '#3a6aff', lw: 5 }); text('CÔNG AN', -20, -86, { font: '800 22px "Baloo 2"', fill: '#fff' }); }
  if (puff > 0) for (let k = 0; k < 3; k++) { const u = ((t * 1.6 + k / 3) % 1); shape(ell(-220 - u * 120, -64 - u * 40, 16 + u * 30, 12 + u * 22, 14), { fill: `rgba(120,116,130,${(1 - u) * .8 * puff})`, lw: 4, line: `rgba(27,20,34,${(1 - u) * puff})` }); }
  pop();
}
export function cart(x, y, s = 1, { t = 0, face = 1 } = {}) {   // xe nước mía Bà 4
  push(); translate(x, y); scale(s * face, s);
  for (const wx of [-120, 120]) shape(ell(wx, -36, 36, 36, 24), { fill: '#2b2440', lw: 6, shade: () => fillOnly(ell(wx, -36, 16, 16, 14), '#b8b8c4', { boil: .2 }) });
  box(-190, -260, 380, 200, '#2fa36b', { shade: () => { fillOnly(rect(80, -270, 140, 220), '#24805a', { boil: .3 }); } });
  shape(rr(-150, -232, 300, 70, 10), { fill: '#fff3c4', lw: 5 });
  text('NƯỚC MÍA', 0, -208, { font: '800 34px "Baloo 2"', fill: '#c8322a' }); text('BÀ 4 · 10K', 0, -176, { font: '800 24px "Baloo 2"', fill: INK });
  box(-190, -390, 380, 130, 'rgba(210,240,255,.55)', { lw: 6 });   // tủ kính
  for (let k = 0; k < 6; k++) { push(); translate(-160 + k * 58, -270); rotate(-.08 + k * .03); shape(rr(-9, -110, 18, 112, 6), { fill: '#a8c84a', lw: 4, shade: () => { for (let j = 0; j < 4; j++) stroke([[-12, -100 + j * 28], [12, -100 + j * 28]], 3, { line: '#6a8a2a' }); } }); pop(); }
  for (let k = 0; k < 3; k++) shape([[120 + k * 0, -420 - k * 0], [150, -420], [146, -392], [124, -392]], { fill: '#f5e9a0', lw: 4 });
  stroke([[190, -150], [260, -200]], 8, { line: '#8a6a4a' });   // tay đẩy
  pop();
}
export function peel(x, y, s = 1, a = 0) {
  push(); translate(x, y); rotate(a); scale(s);
  for (const k of [-1, 0, 1]) shape(spline([[0, 0], [k * 30, -10], [k * 48, 6], [k * 30, 10]]), { fill: k ? '#ffd93a' : '#f2c21e', lw: 5 });
  shape(ell(0, 0, 16, 8, 12), { fill: '#f2c21e', lw: 5 });
  pop();
}
export function sandal(x, y, a = 0) { push(); translate(x, y); rotate(a); shape(rr(-34, -8, 68, 16, 7), { fill: '#e8d24a', lw: 5 }); stroke(quad([-10, -6], [0, -24], [12, -6], 8), 4); pop(); }
export function bell(x, y, { ring = 0, t = 0 } = {}) {
  push(); translate(x + (ring ? Math.sin(t * 90) * 4 * ring : 0), y);
  box(-30, -20, 60, 40, '#6a6276'); shape(arc(0, 20, 70, 70, Math.PI, TAU, 30).concat([[70, 20], [-70, 20]]), { fill: '#e8c84a', lw: 7, shade: () => fillOnly(ell(30, 0, 30, 60, 14), '#c8a42a', { boil: .3 }) });
  dot(0, 30, 12);
  if (ring) for (const sx of [-1, 1]) for (let k = 0; k < 3; k++) stroke(arc(0, -10, 100 + k * 26, 70 + k * 20, sx > 0 ? -.5 : Math.PI - .4, sx > 0 ? .4 : Math.PI + .5, 8), 5);
  pop();
}
function wires(x0, x1, y0, n = 4, t = 0) {
  for (let k = 0; k < n; k++) { const y = y0 + k * 14, sag = 40 + k * 8; stroke(quad([x0, y], [(x0 + x1) / 2, y + sag + Math.sin(t * .7 + k) * 3], [x1, y + k * 3], 24), 3.5, { boil: .7 }); }
}
function pole(x, y) { box(x - 14, y - 560, 28, 560, '#a8a298'); for (let k = 0; k < 3; k++) box(x - 50, y - 540 + k * 30, 100, 10, '#8a847a', { lw: 4 }); }
function tree(x, y, s = 1, col = '#3f9a4a', colS = '#2e7a38', trunk = '#8a5a3a') {
  push(); translate(x, y); scale(s);
  shape(noodle([0, 0], [10, -320], 10, 70, 46), { fill: trunk, lw: 7 });
  for (const [dx, dy, r] of [[-120, -360, 120], [100, -380, 130], [0, -470, 150], [-40, -330, 110], [150, -300, 90]]) shape(ell(dx, dy, r, r * .8, 26), { fill: col, lw: 7, shade: () => fillOnly(ell(dx + r * .35, dy + r * .35, r * .8, r * .6, 18), colS, { boil: .4 }) });
  pop();
}
function flag(x, y, t) { stroke([[x, y], [x, y - 300]], 7); const w = Math.sin(t * 4) * 8; shape([[x, y - 300], [x + 110, y - 290 + w], [x + 110, y - 220 + w], [x, y - 230]], { fill: '#e8322a', lw: 5 }); star(x + 55, y - 258 + w * .5, 16, '#ffdd3a'); }
export function star(x, y, r, col) { const p = []; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr_ = i % 2 ? r * .45 : r; p.push([x + Math.cos(a) * rr_, y + Math.sin(a) * rr_]); } shape(p, { fill: col, lw: 3, boil: .3 }); }

// —— BẾP NHÀ NU (sáng): kem, cam đào, xanh ngọc ——
export function kitchen(t, o = {}) {
  box(-600, -200, 3200, 1100, '#ffe9c9', { boil: .3, shade: () => fillOnly(rect(-600, 560, 3200, 340), '#ffd9a8', { boil: .3 }) });
  stroke([[-600, 560], [2600, 560]], 5);
  // cửa sổ
  box(160, 120, 420, 330, '#9fe3dc', { shade: () => { fillOnly(rect(160, 330, 420, 130), '#7fcfc2', { boil: .3 }); fillOnly(ell(480, 200, 46, 46, 20), '#fff3a0', { boil: .3 }); } });
  stroke([[370, 120], [370, 450]], 6); stroke([[160, 285], [580, 285]], 6);
  shape(spline([[130, 110], [220, 120], [260, 300], [200, 470], [130, 470]]), { fill: '#ff8f6b', lw: 6 }); shape(spline([[610, 110], [520, 120], [480, 300], [540, 470], [610, 470]]), { fill: '#ff8f6b', lw: 6 });
  // đồng hồ treo tường
  shape(ell(1000, 200, 70, 70, 30), { fill: '#fff', lw: 7 }); const hh = (o.clock ?? 6.75) / 12 * TAU, mm = ((o.clock ?? 6.75) % 1) * TAU;
  stroke([[1000, 200], [1000 + Math.sin(hh) * 36, 200 - Math.cos(hh) * 36]], 7); stroke([[1000, 200], [1000 + Math.sin(mm) * 54, 200 - Math.cos(mm) * 54]], 5);
  // lịch + kệ
  box(1250, 110, 170, 210, '#fff', { shade: () => fillOnly(rect(1250, 110, 170, 50), '#e8322a', { boil: .3 }) }); text('3', 1335, 240, { font: '800 90px "Baloo 2"', fill: INK });
  box(1520, 300, 420, 24, '#c08a5a'); for (let k = 0; k < 4; k++) shape(rr(1550 + k * 95, 220, 60, 80, 10), { fill: ['#ff6b6b', '#ffd23a', '#6bd0ff', '#9be37a'][k], lw: 5 });
  // tủ lạnh
  box(1980, 100, 300, 700, '#d8f0ff', { shade: () => fillOnly(rect(2180, 90, 120, 720), '#b0d4ea', { boil: .3 }) }); stroke([[1980, 330], [2280, 330]], 6); box(2010, 200, 20, 90, '#8a8a96', { lw: 4 });
  // quạt trần
  push(); translate(960, -40); stroke([[0, -200], [0, 0]], 6); push(); scale(1, .25); rotate(t * 9); for (let k = 0; k < 3; k++) { rotate(TAU / 3); shape(ell(120, 0, 120, 30, 16), { fill: '#f6f2e8', lw: 5 }); } pop(); shape(ell(0, 0, 30, 18, 14), { fill: '#d8d2c4', lw: 5 }); pop();
  // sàn gạch bông
  box(-600, 900, 3200, 400, '#e8a87c', { boil: .3, shade: () => { for (let i = -6; i < 30; i++) for (let j = 0; j < 4; j++) if ((i + j) % 2) fillOnly(rect(i * 110, 900 + j * 60, 110, 60), '#d98f62', { boil: .2 }); } });
  stroke([[-600, 900], [2600, 900]], 6);
  if (o.table !== false) kitchenTable(t);
}
export function stool(x, y) { box(x - 50, y, 100, 22, '#c98a52'); box(x - 40, y + 22, 16, 900 - y - 22, '#a86d3a'); box(x + 24, y + 22, 16, 900 - y - 22, '#a86d3a'); }
export function kitchenTable(t) {
  {
    box(860, 640, 820, 34, '#c98a52', { shade: () => fillOnly(rect(860, 660, 820, 20), '#a86d3a', { boil: .3 }) });
    for (const lx of [900, 1620]) box(lx, 674, 26, 226, '#a86d3a');
    // tô hủ tiếu + khói
    shape(spline([[1300, 600], [1420, 600], [1400, 642], [1320, 642]]), { fill: '#ffffff', lw: 6, shade: () => fillOnly(rect(1290, 590, 140, 16), '#f0c060', { boil: .2 }) });
    for (let k = 0; k < 2; k++) { const u = (t * .6 + k * .5) % 1; stroke(spline([[1340 + k * 40, 590 - u * 60], [1352 + k * 40, 570 - u * 60], [1336 + k * 40, 548 - u * 60]], false), 4, { line: `rgba(255,255,255,${.8 * (1 - u)})` }); }
    shape(rr(940, 612, 70, 28, 6), { fill: '#6bd0ff', lw: 5 });   // ly
  }
}

// —— HẺM SÀI GÒN: nhà ống, dây điện, chậu kiểng ——
export function alley(t, o = {}) {
  const sun = o.sunset;
  bands(sun ? ['#ff9a7a', '#ffb88a', '#ffd3a0'] : ['#8fd3ff', '#a8ddff', '#c4e8ff'], -400, 360);
  const cols = sun ? ['#d88a8a', '#c98aa8', '#e0a070', '#b88ac0', '#d8a080'] : ['#ffd23a', '#ff9a6b', '#7fd0c2', '#f6a3c8', '#a8d86b', '#ffbf6b'];
  for (let i = 0; i < 16; i++) {
    const x = -400 + i * 300, h = 520 + hash(i * 3.3) * 160, cl = cols[i % cols.length];
    box(x, 900 - h, 300, h, cl, { shade: () => { fillOnly(rect(x + 220, 900 - h, 90, h), 'rgba(0,0,0,.12)', { boil: .3 }); } });
    box(x + 40, 900 - h + 60, 90, 110, '#8fd0ff', { lw: 5 }); box(x + 170, 900 - h + 60, 90, 110, '#8fd0ff', { lw: 5 });
    box(x + 20, 900 - h + 200, 260, 26, '#d8d2c4', { lw: 5 });   // ban công
    for (let k = 0; k < 3; k++) shape(ell(x + 60 + k * 90, 900 - h + 190, 26, 22, 12), { fill: '#4caf50', lw: 4 });
    box(x + 30, 640, 240, 260, sun ? '#a8a0b8' : '#c8ccd4', { lw: 6, shade: () => { for (let k = 0; k < 12; k++) stroke([[x + 30, 650 + k * 21], [x + 270, 650 + k * 21]], 3, { line: '#9aa0aa' }); } });   // cửa cuốn
    const sign = ['TẠP HOÁ', 'CẮT TÓC', 'PHỞ', 'SỬA XE', 'BÁNH MÌ', 'CÀ PHÊ'][i % 6];
    if (i % 2 === 0) { shape(rr(x + 50, 560, 200, 60, 8), { fill: '#fff6d8', lw: 5 }); text(sign, x + 150, 591, { font: '800 30px "Baloo 2"', fill: '#c8322a' }); }
    shape(rr(x + 230, 820, 50, 80, 6), { fill: '#c86a3a', lw: 5 }); shape(ell(x + 255, 800, 46, 40, 16), { fill: '#3f9a4a', lw: 5 });
  }
  for (let i = 0; i < 6; i++) pole(-200 + i * 900, 900), wires(-200 + i * 900, 700 + i * 900, 360, 5, t);
  box(-600, 900, 5600, 400, sun ? '#b89a8a' : '#cfc6b8', { boil: .3, shade: () => fillOnly(rect(-600, 980, 5600, 300), sun ? '#a88a7a' : '#bdb2a2', { boil: .2 }) });
  stroke([[-600, 900], [5000, 900]], 6);
}

// —— PHỐ TRƯỜNG HỌC (cổng trường, góc cây, đầu hẻm) — pal: 'noon' (nhạt nhẽo), 'pm' (tươi), 'gold' (chiều tà)
const PAL = {
  noon: { sky: ['#d8cfae', '#e2d9b8', '#ebe3c4'], wall: '#c9bd8a', wallS: '#b2a674', gate: '#9a8a5a', tree: '#8a9a5a', treeS: '#6e7d44', walk: '#cfc6b0', road: '#9a948a', bld: ['#b8a890', '#a89a88', '#c4b49a'] },
  pm: { sky: ['#5ab8ff', '#7cc8ff', '#a6dbff'], wall: '#ffd23a', wallS: '#e8b418', gate: '#2f7fd8', tree: '#3f9a4a', treeS: '#2e7a38', walk: '#e0d6c4', road: '#6e6a7a', bld: ['#ff9a6b', '#7fd0c2', '#f6a3c8'] },
  gold: { sky: ['#ff8a5a', '#ffae6b', '#ffd08a'], wall: '#ffc04a', wallS: '#e89a2a', gate: '#3a6ac0', tree: '#5a8a3a', treeS: '#3e6a2a', walk: '#e8c8a4', road: '#7a6a7a', bld: ['#e88a6a', '#c88aa0', '#e0a070'] },
};
export const GATE_X = 1700, TREE_X = 3100, ALLEY_X = 3950;
export function street(t, o = {}) {
  const p = PAL[o.pal || 'pm'];
  bands(p.sky, -500, 420);
  if (o.sun != null) { const sx = lerp(-200, 4600, o.sun), sy = 120 + Math.pow(o.sun * 2 - 1, 2) * 300 - 260; shape(ell(sx, sy, 70, 70, 26), { fill: '#fff3a0', lw: 6 }); }
  for (let i = 0; i < 14; i++) { const x = -800 + i * 420, h = 380 + hash(i * 5.1) * 200; box(x, 520 - h, 380, h + 10, p.bld[i % 3], { lw: 5 }); for (let k = 0; k < 3; k++) box(x + 40 + k * 110, 560 - h, 60, 60, '#cfe9ff', { lw: 4 }); }
  // tường trường + cổng
  box(-800, 460, 3400, 440, p.wall, { shade: () => { fillOnly(rect(-800, 820, 3400, 80), p.wallS, { boil: .3 }); for (let k = 0; k < 14; k++) fillOnly(rect(-760 + k * 240, 500, 150, 220), '#bfe6ff', { boil: .2 }); } });
  for (let k = 0; k < 14; k++) stroke([[-760 + k * 240, 610], [-610 + k * 240, 610]], 4);
  box(GATE_X - 360, 240, 60, 660, p.wallS); box(GATE_X + 300, 240, 60, 660, p.wallS);
  shape(rr(GATE_X - 400, 180, 800, 120, 20), { fill: p.gate, lw: 7 });
  text('TRƯỜNG TIỂU HỌC HOA PHƯỢNG', GATE_X, 242, { font: '800 50px "Baloo 2"', fill: '#fff', outlineW: 8, outlineCol: INK });
  const open = o.gateOpen ?? 1;
  for (let k = 0; k < 9; k++) { const gx = GATE_X - 300 + k * 66 * (1 - open * .85); stroke([[gx, 320], [gx, 900]], 7, { line: '#3a3a4a' }); }
  stroke([[GATE_X - 300, 340], [GATE_X - 300 + 528 * (1 - open * .85), 340]], 7, { line: '#3a3a4a' });
  flag(GATE_X - 330, 180, t);
  // dãy nhà phố giữa trường và đầu hẻm (lấp kín nền)
  const SHOP = [['#f2a65a', 'TẠP HÓA'], ['#7fc7a8', 'PHỞ'], ['#e8829a', 'TIỆM SỬA XE'], ['#9db4e8', 'BÁNH MÌ']];
  for (let i = 0; i < 4; i++) {
    const x = 2600 + i * 322, [c, nm] = SHOP[i];
    box(x, 380, 322, 520, c, { lw: 5, shade: () => { fillOnly(rect(x + 30, 610, 262, 290), '#d8d4cc', { boil: .2 }); for (let k = 0; k < 9; k++) stroke([[x + 30, 630 + k * 30], [x + 292, 630 + k * 30]], 3, { line: 'rgba(0,0,0,.18)' }); } });
    box(x + 60, 420, 80, 80, '#cfe9ff', { lw: 4 }); box(x + 182, 420, 80, 80, '#cfe9ff', { lw: 4 });
    shape(rr(x + 36, 530, 250, 56, 10), { fill: '#fffaf0', lw: 5 });
    text(nm, x + 161, 560, { font: '800 28px "Baloo 2"', fill: INK });
  }
  box(ALLEY_X + 340, 330, 80, 570, p.bld[1], { lw: 5 });
  // cây lớn góc đường + cột điện
  tree(TREE_X, 900, 1.15, p.tree, p.treeS);
  pole(2650, 900); pole(4300, 900); wires(2650, 4300, 360, 5, t); wires(-400, 2650, 380, 4, t);
  // đầu hẻm
  box(ALLEY_X - 60, 300, 40, 600, '#a8a298'); box(ALLEY_X + 300, 300, 40, 600, '#a8a298');
  shape(rr(ALLEY_X - 80, 250, 440, 80, 12), { fill: '#2f7fd8', lw: 6 }); text('HẺM 7 · XÓM CẢNH GIÁC', ALLEY_X + 140, 292, { font: '800 30px "Baloo 2"', fill: '#fff' });
  box(ALLEY_X - 20, 330, 320, 570, '#6a5a7a', { boil: .4 });
  for (let i = 0; i < 4; i++) box(4400 + i * 300, 360 - i * 30, 300, 540 + i * 30, p.bld[(i + 1) % 3], { lw: 5 });
  // vỉa hè + đường
  box(-800, 900, 6000, 60, p.walk, { shade: () => { for (let k = 0; k < 60; k++) stroke([[-800 + k * 100, 900], [-800 + k * 100, 960]], 3, { line: 'rgba(0,0,0,.15)' }); } });
  box(-800, 960, 6000, 400, p.road, { boil: .3 });
  for (let k = 0; k < 30; k++) box(-760 + k * 220, 1040, 120, 14, '#f6f2e8', { lw: 3 });
}

// —— SÂN TRƯỜNG (bên trong cổng) ——
export function yard(t, o = {}) {
  bands(['#5ab8ff', '#7cc8ff', '#a6dbff'], -500, 300);
  box(-400, 160, 2600, 640, '#ffd23a', { shade: () => { fillOnly(rect(-400, 470, 2600, 20), '#e8b418', { boil: .3 }); } });
  for (let k = 0; k < 9; k++) { box(-340 + k * 280, 230, 160, 180, '#bfe6ff', { lw: 5 }); box(-340 + k * 280, 520, 120, 280, k % 2 ? '#2f7fd8' : '#e8322a', { lw: 5 }); }
  box(-400, 140, 2600, 30, '#c8322a');
  flag(300, 900, t); tree(1500, 900, .95);
  // chòi bảo vệ
  box(1780, 520, 340, 380, '#e8e2d4', { shade: () => fillOnly(rect(1800, 580, 140, 120), '#9fe3dc', { boil: .2 }) });
  shape([[1760, 530], [2140, 530], [2100, 470], [1800, 470]], { fill: '#2f7fd8', lw: 6 }); text('BẢO VỆ', 1960, 506, { font: '800 32px "Baloo 2"', fill: '#fff' });
  box(-400, 900, 2800, 400, '#e0d6c4', { boil: .3, shade: () => { for (let k = 0; k < 28; k++) stroke([[-400 + k * 100, 900], [-500 + k * 120, 1300]], 3, { line: 'rgba(0,0,0,.08)' }); } });
  stroke([[-400, 900], [2400, 900]], 6);
}

// —— NGÃ TƯ KẸT XE ——
export function intersection(t, o = {}) {
  bands(['#a8a8b8', '#b8b8c4', '#c8c8d0'], -500, 380);
  for (let i = 0; i < 10; i++) { const x = -600 + i * 360, h = 420 + hash(i * 2.7) * 250; box(x, 560 - h, 340, h, ['#9a9aac', '#b0a8a0', '#a0aab0'][i % 3], { lw: 5 }); for (let k = 0; k < 6; k++) box(x + 30 + (k % 3) * 100, 600 - h + Math.floor(k / 3) * 120, 60, 70, '#d8e8f0', { lw: 4 }); }
  shape(rr(1300, 120, 520, 160, 10), { fill: '#fff6d8', lw: 6 }); text('ĐỘI MŨ BẢO HIỂM!', 1560, 200, { font: '800 48px "Baloo 2"', fill: '#2f7fd8' });
  // đèn giao thông
  push(); translate(2050, 900); box(-10, -620, 20, 620, '#3a3a4a'); box(-50, -760, 100, 230, '#2b2440');
  dot(0, -720, 26, '#ff3a3a'); dot(0, -645, 26, '#5a4a2a'); dot(0, -570, 26, '#2a4a2a');
  shape(rr(60, -700, 120, 70, 8), { fill: '#1e1a24', lw: 5 }); text(String(88 - Math.floor(t) % 60).padStart(2, '0'), 120, -662, { font: '400 64px VT323', fill: '#ff3a3a' });
  pop();
  box(-800, 560, 4000, 800, '#6e6a7a', { boil: .3 });
  for (let k = 0; k < 20; k++) box(-760 + k * 220, 760, 120, 12, '#f6f2e8', { lw: 3 });
  // khói xe
  for (let k = 0; k < 8; k++) { const u = (t * .35 + k / 8) % 1; shape(ell(-200 + k * 380 + u * 80, 700 - u * 260, 50 + u * 80, 30 + u * 50, 16), { fill: `rgba(220,214,206,${.55 * (1 - u)})`, lw: 4, line: `rgba(27,20,34,${.6 * (1 - u)})` }); }
}

// —— nền thẻ bài học ——
export function paper(t, col = '#fff3d6') {
  box(-200, -200, 2400, 1500, col, { boil: .2, shade: () => { for (let k = 0; k < 30; k++) stroke([[-200, k * 50], [2400, k * 50]], 2, { line: 'rgba(120,90,60,.12)' }); } });
}
