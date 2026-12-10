import { init, frame, reset, translate, scale, screenRect, text } from './toon.js';
import { person, dog, gadget, WHO } from './cast.js';
init(document.getElementById('c'));
await document.fonts.load('800 40px "Baloo 2"'); await document.fonts.load('400 40px VT323');
window.DUR = 2;
window.render = t => {
  frame(t); screenRect('#e9e2d0');
  const row1 = ['NU','MOM','DAD','HM','BG','B4'], row2 = ['TEA','GUA','QTD','PAR','XO1'];
  row1.forEach((c,i)=>{ reset(); person({c, x: 160 + i*300, y: 520, s: .8, t, mouth:{o: i%2? .5:0, sm:.4}, look:[.3,0]}); text(WHO[c][0], 160+i*300, 545, {font:'800 26px "Baloo 2"'}); });
  row2.forEach((c,i)=>{ reset(); person({c, x: 160 + i*300, y: 1030, s: .8, t, face: i%2?-1:1, brow: i===1?-1:1, armR:{h:[90,-40],bend:30}}); text((WHO[c]||[c])[0], 160+i*300, 1060, {font:'800 26px "Baloo 2"'}); });
  reset(); dog({x: 1660, y: 1000, s: 1, t, bark: .6, run: t}); gadget(1700, 760, 1, {screen:'123456', beep:1});
};
window.render(0.5); window.READY = true;
