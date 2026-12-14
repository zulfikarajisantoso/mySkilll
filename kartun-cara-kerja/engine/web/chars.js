// chars.js — flat 2D "kepala bulat" characters (round head, thick ink outline, stick limbs)
// drawn on a canvas every frame and shown as a camera-facing billboard inside the 3D world.
import { THREE, rng, clamp } from './core.js';

const INK = '#141414';
const CW = 512, CH = 1024;          // canvas size; character stands on the bottom edge
const HX = 256, HY = 240, HR = 150; // head centre + radius

// ---------- shirt patterns ----------
function pattern(ctx, kind, base, accent) {
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const x = c.getContext('2d'); x.fillStyle = base; x.fillRect(0, 0, 64, 64);
  if (kind === 'batik') {          // arcs + dots like the teal batik shirt
    x.strokeStyle = accent; x.lineWidth = 4; x.fillStyle = INK;
    for (const [px, py] of [[16, 16], [48, 48]]) {
      x.beginPath(); x.arc(px, py, 10, Math.PI, 0); x.stroke();
      x.beginPath(); x.arc(px, py + 2, 4, 0, 7); x.fill();
      x.fillStyle = accent; x.beginPath(); x.arc(px, py + 2, 1.8, 0, 7); x.fill(); x.fillStyle = INK;
    }
  } else if (kind === 'kotak') {   // plaid / flannel
    x.fillStyle = accent; x.globalAlpha = .55; x.fillRect(0, 26, 64, 12); x.fillRect(26, 0, 12, 64);
    x.globalAlpha = 1; x.strokeStyle = INK; x.lineWidth = 2.5;
    x.beginPath(); x.moveTo(0, 32); x.lineTo(64, 32); x.moveTo(32, 0); x.lineTo(32, 64); x.stroke();
    x.lineWidth = 1.5; x.beginPath(); x.moveTo(0, 8); x.lineTo(64, 8); x.moveTo(8, 0); x.lineTo(8, 64); x.stroke();
  } else if (kind === 'garis') {   // horizontal stripes
    x.fillStyle = accent; x.fillRect(0, 0, 64, 14); x.fillRect(0, 32, 64, 14);
  } else if (kind === 'bunga') {   // floral (daster)
    x.fillStyle = accent;
    for (const [px, py] of [[16, 18], [48, 46]]) for (let k = 0; k < 5; k++) {
      const a = k / 5 * 6.283; x.beginPath(); x.arc(px + Math.cos(a) * 6, py + Math.sin(a) * 6, 4.5, 0, 7); x.fill();
    }
  }
  return ctx.createPattern(c, 'repeat');
}

// ---------- the drawing ----------
// look: { kulit, baju:{motif,warna,aksen,kancing}, celana, topi:'peci'|'rambut'|'caping'|'jilbab'|'rambutPanjang'|'botak'|'helm', warnaTopi, kumis, kacamata, gendut }
// st:   { ekspresi:'datar'|'cemas'|'senang'|'kaget'|'marah'|'sedih'|'bingung', mulut 0..1, lihat -1..1, kedip bool, keringat bool, lenganL, lenganR (radians, 0 = hanging) }
export function drawKarakter(ctx, look, st) {
  ctx.clearRect(0, 0, CW, CH);
  ctx.lineJoin = ctx.lineCap = 'round';
  const skin = look.kulit || '#d99a62';
  const bw = look.gendut ? 270 : 220;                 // body width
  const top = 385, bot = 655;

  // legs
  ctx.strokeStyle = look.celana || '#1c2340'; ctx.lineWidth = 16;
  for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(HX + s * 45, bot - 10); ctx.lineTo(HX + s * 52, 975); ctx.stroke(); }
  ctx.fillStyle = INK;
  for (const s of [-1, 1]) { ctx.beginPath(); ctx.ellipse(HX + s * 66, 985, 30, 13, 0, 0, 7); ctx.fill(); }

  // arms (behind body), hands as small skin dots
  const arm = (s, ang) => {
    const sx = HX + s * (bw / 2 - 4), sy = top + 45, L = 225;
    const ex = sx + Math.sin(ang) * L * s, ey = sy + Math.cos(ang) * L;
    ctx.strokeStyle = '#2a2f4a'; ctx.lineWidth = 15;
    ctx.beginPath(); ctx.moveTo(sx, sy); ctx.lineTo(ex, ey); ctx.stroke();
    ctx.fillStyle = INK; ctx.beginPath(); ctx.arc(ex, ey, 16, 0, 7); ctx.fill();
  };
  arm(-1, st.lenganL ?? 0.18); arm(1, st.lenganR ?? 0.18);

  // body / shirt
  const b = look.baju || {};
  ctx.beginPath();
  ctx.moveTo(HX - bw / 2 + 25, top); ctx.lineTo(HX + bw / 2 - 25, top);
  ctx.quadraticCurveTo(HX + bw / 2 + 8, top + 10, HX + bw / 2, top + 70);
  ctx.lineTo(HX + bw / 2 - 8, bot); ctx.lineTo(HX - bw / 2 + 8, bot); ctx.lineTo(HX - bw / 2, top + 70);
  ctx.quadraticCurveTo(HX - bw / 2 - 8, top + 10, HX - bw / 2 + 25, top);
  ctx.closePath();
  ctx.fillStyle = b.motif && b.motif !== 'polos' ? pattern(ctx, b.motif, b.warna || '#2f6f6a', b.aksen || '#e9c14a') : (b.warna || '#3d6fb0');
  ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 10; ctx.stroke();
  if (b.kancing !== false) {      // shirt buttons
    ctx.fillStyle = '#f4f1e8';
    for (let y = top + 45; y < bot - 20; y += 48) { ctx.beginPath(); ctx.arc(HX, y, 6, 0, 7); ctx.fill(); }
  }

  // head
  const lx = clamp(st.lihat || 0, -1, 1) * 22; // face features shift towards where they look
  ctx.beginPath(); ctx.arc(HX, HY, HR, 0, 7); ctx.fillStyle = skin; ctx.fill();
  ctx.lineWidth = 14; ctx.strokeStyle = INK; ctx.stroke();

  // headwear
  const topi = look.topi || 'rambut', wt = look.warnaTopi || INK;
  ctx.fillStyle = wt; ctx.strokeStyle = INK; ctx.lineWidth = 12;
  if (topi === 'peci') {
    ctx.beginPath(); ctx.moveTo(HX - 145, 175); ctx.lineTo(HX - 135, 85); ctx.quadraticCurveTo(HX, 70, HX + 135, 85); ctx.lineTo(HX + 145, 175); ctx.closePath();
    ctx.fill(); ctx.stroke();
  } else if (topi === 'rambut') {
    ctx.beginPath(); ctx.arc(HX, HY, HR, Math.PI * 1.02, Math.PI * 1.98);
    ctx.quadraticCurveTo(HX + 60, HY - 70, HX - 10, HY - 85);
    ctx.quadraticCurveTo(HX - 90, HY - 60, HX - HR + 2, HY - 5);
    ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#ffffff'; ctx.globalAlpha = .55;                   // hair shine
    ctx.beginPath(); ctx.ellipse(HX + 95, HY - 95, 9, 16, .5, 0, 7); ctx.fill(); ctx.globalAlpha = 1;
  } else if (topi === 'rambutPanjang') {
    ctx.beginPath(); ctx.arc(HX, HY, HR + 6, Math.PI * .95, Math.PI * 2.05);
    ctx.lineTo(HX + HR + 10, HY + 190); ctx.lineTo(HX + HR - 40, HY + 190); ctx.lineTo(HX + HR - 50, HY - 40);
    ctx.quadraticCurveTo(HX, HY - 110, HX - HR + 50, HY - 40); ctx.lineTo(HX - HR + 40, HY + 190); ctx.lineTo(HX - HR - 10, HY + 190);
    ctx.closePath(); ctx.fill(); ctx.stroke();
  } else if (topi === 'jilbab') {
    ctx.beginPath(); ctx.arc(HX, HY + 5, HR + 18, Math.PI * .7, Math.PI * 2.3);
    ctx.quadraticCurveTo(HX + 120, HY + 230, HX, HY + 235); ctx.quadraticCurveTo(HX - 120, HY + 230, HX - HR + 20, HY + 130);
    ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.ellipse(HX, HY + 20, HR - 38, HR - 22, 0, 0, 7); ctx.fillStyle = skin; ctx.fill(); ctx.lineWidth = 8; ctx.stroke();
  } else if (topi === 'caping') {
    ctx.fillStyle = look.warnaTopi || '#d9b45a';
    ctx.beginPath(); ctx.moveTo(HX - 230, 150); ctx.lineTo(HX, 30); ctx.lineTo(HX + 230, 150); ctx.closePath(); ctx.fill(); ctx.stroke();
  } else if (topi === 'helm') {
    ctx.fillStyle = look.warnaTopi || '#c0392b';
    ctx.beginPath(); ctx.arc(HX, HY, HR + 12, Math.PI, 0); ctx.lineTo(HX + HR + 12, HY - 10); ctx.lineTo(HX - HR - 12, HY - 10); ctx.closePath(); ctx.fill(); ctx.stroke();
  }

  // eyebrows
  const ex = 52, ey = HY + 5, e = st.ekspresi || 'datar';
  ctx.strokeStyle = INK; ctx.lineWidth = 8;
  const brow = { datar: [0, 0], cemas: [-14, 10], sedih: [-14, 10], marah: [14, -6], kaget: [-22, -22], senang: [-8, -8], bingung: [-16, 8] }[e] || [0, 0];
  for (const s of [-1, 1]) {
    const inner = e === 'bingung' && s === 1 ? -brow[0] : brow[0];
    ctx.beginPath(); ctx.moveTo(HX + lx + s * (ex - 26), ey - 38 + inner); ctx.lineTo(HX + lx + s * (ex + 22), ey - 38 + brow[1]); ctx.stroke();
  }
  // eyes
  ctx.fillStyle = INK;
  for (const s of [-1, 1]) {
    const x = HX + lx + s * ex;
    if (st.kedip) { ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(x - 11, ey); ctx.lineTo(x + 11, ey); ctx.stroke(); continue; }
    if (e === 'senang') { ctx.lineWidth = 7; ctx.beginPath(); ctx.arc(x, ey + 6, 12, Math.PI * 1.15, Math.PI * 1.85); ctx.stroke(); continue; }
    if (e === 'kaget') {
      ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(x, ey, 19, 0, 7); ctx.fill(); ctx.lineWidth = 5; ctx.stroke();
      ctx.fillStyle = INK; ctx.beginPath(); ctx.arc(x + lx * .2, ey, 7, 0, 7); ctx.fill(); continue;
    }
    ctx.beginPath(); ctx.arc(x, ey, 10, 0, 7); ctx.fill();
    if (e === 'datar') { // half-closed, unimpressed lids
      ctx.fillStyle = skin; ctx.fillRect(x - 13, ey - 14, 26, 12); ctx.fillStyle = INK;
      ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(x - 13, ey - 2); ctx.lineTo(x + 13, ey - 2); ctx.stroke();
    }
  }
  // moustache
  const my = HY + 52;
  if (look.kumis) {
    ctx.lineWidth = 7; ctx.beginPath();
    ctx.moveTo(HX + lx - 32, my + 6); ctx.quadraticCurveTo(HX + lx - 16, my - 8, HX + lx, my + 2);
    ctx.quadraticCurveTo(HX + lx + 16, my - 8, HX + lx + 32, my + 6); ctx.stroke();
  }
  // mouth
  const mo = clamp(st.mulut || 0), mY = my + 26;
  ctx.lineWidth = 6; ctx.strokeStyle = INK;
  if (mo > .08) {
    ctx.fillStyle = '#5a1d1d'; ctx.beginPath(); ctx.ellipse(HX + lx, mY + mo * 6, 16 + mo * 4, 4 + mo * 20, 0, 0, 7); ctx.fill(); ctx.stroke();
  } else if (e === 'senang') { ctx.beginPath(); ctx.arc(HX + lx, mY - 12, 22, .3, Math.PI - .3); ctx.stroke(); }
  else if (e === 'sedih') { ctx.beginPath(); ctx.arc(HX + lx, mY + 16, 18, Math.PI + .4, -.4); ctx.stroke(); }
  else if (e === 'kaget') { ctx.beginPath(); ctx.ellipse(HX + lx, mY + 4, 10, 14, 0, 0, 7); ctx.stroke(); }
  else if (e === 'cemas' || e === 'bingung') { // wavy worried mouth
    ctx.beginPath(); ctx.moveTo(HX + lx - 22, mY);
    for (let k = 1; k <= 4; k++) ctx.quadraticCurveTo(HX + lx - 22 + (k - .5) * 11, mY + (k % 2 ? -7 : 7), HX + lx - 22 + k * 11, mY);
    ctx.stroke();
  } else { ctx.beginPath(); ctx.moveTo(HX + lx - 16, mY); ctx.lineTo(HX + lx + 16, mY); ctx.stroke(); }
  // glasses
  if (look.kacamata) {
    ctx.lineWidth = 6;
    for (const s of [-1, 1]) { ctx.beginPath(); ctx.arc(HX + lx + s * ex, ey, 24, 0, 7); ctx.stroke(); }
    ctx.beginPath(); ctx.moveTo(HX + lx - ex + 24, ey); ctx.lineTo(HX + lx + ex - 24, ey); ctx.stroke();
  }
  // sweat drop
  if (st.keringat) {
    const x = HX + HR - 25, y = HY - 95;
    ctx.fillStyle = '#7fd3ff'; ctx.beginPath(); ctx.moveTo(x, y - 26);
    ctx.quadraticCurveTo(x + 18, y, x, y + 10); ctx.quadraticCurveTo(x - 18, y, x, y - 26); ctx.fill();
    ctx.lineWidth = 5; ctx.stroke();
  }
}

// ---------- 3D billboard wrapper ----------
export class Karakter {
  constructor(stage, id, look = {}) {
    this.stage = stage; this.id = id; this.look = look;
    this.canvas = document.createElement('canvas'); this.canvas.width = CW; this.canvas.height = CH;
    this.ctx = this.canvas.getContext('2d');
    this.tex = new THREE.CanvasTexture(this.canvas); this.tex.colorSpace = THREE.SRGBColorSpace;
    const h = look.tinggi || 1.75, w = h * CW / CH;
    const geo = new THREE.PlaneGeometry(w, h); geo.translate(0, h / 2, 0);
    this.plane = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: this.tex, transparent: true, alphaTest: .5 }));
    this.plane.castShadow = true;
    this.plane.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: this.tex, alphaTest: .5 });
    this.group = new THREE.Group(); this.group.add(this.plane);
    const sh = new THREE.Mesh(new THREE.CircleGeometry(w * .45, 20), new THREE.MeshBasicMaterial({ color: '#000', transparent: true, opacity: .25, depthWrite: false }));
    sh.rotation.x = -Math.PI / 2; sh.position.y = .01; sh.scale.y = .45; this.group.add(sh);
    this.st = { ekspresi: look.ekspresi || 'datar', mulut: 0, lihat: 0, kedip: false, keringat: false, lenganL: .18, lenganR: .18 };
    this.blinkSeed = rng(id.length * 97 + 13);
    this.blinks = Array.from({ length: 80 }, (_, i) => i * 3.1 + this.blinkSeed() * 2.5);
    stage.characters.push(this); stage.scene.add(this.group);
  }
  at(x, y, z) { this.group.position.set(x, y, z); return this; }
  set(p) { Object.assign(this.st, p); return this; }
  // called every frame by the engine; talk = 0..1 mouth amount when this character is speaking
  frame(t, talk) {
    const st = this.st;
    st.kedip = this.blinks.some(b => t > b && t < b + .12);
    st.mulut = talk;
    const base = this.look.lengan ?? .18;
    if (talk > 0 && !this._armLock) {   // small talking gesture
      st.lenganR = base + Math.max(0, Math.sin(t * 3.1)) * .35 * (this.look.gestur ?? 1);
    } else if (!this._armLock) st.lenganR = base;
    drawKarakter(this.ctx, this.look, st);
    this.tex.needsUpdate = true;
    // face the camera (yaw only) and bob a little while talking
    const c = this.stage.camera.position, g = this.group.position;
    this.plane.rotation.y = Math.atan2(c.x - g.x, c.z - g.z);
    this.plane.position.y = talk > 0 ? Math.abs(Math.sin(t * 9)) * .012 : 0;
  }
}
