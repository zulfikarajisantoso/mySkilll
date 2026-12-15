// adegan.js — declarative scenes. You list WHAT is discussed per line of script; the engine works out
// the camera (auto-framing), label positions (auto layout) and timing (the spoken keyword) by itself.
import { THREE, clamp, ease } from './core.js';
import { ghost, judul } from './mekanisme.js';

const norm = s => s.toLowerCase().replace(/[^\p{L}\p{N}]/gu, '');
const V = (...a) => new THREE.Vector3(...a);
export const titik = (obj, l) => () => obj.localToWorld(V(...l));   // a point fixed on an object (follows it when it moves)
const ARAH = { depan: [0, .08, 1], serong: [.35, .12, 1], kiri: [-.8, .12, 1], kanan: [.8, .12, 1], atas: [0, 1, .4] };
const W = 1080, H = 1920;

export function adegan({ stage: S, tl, daftar, lead = .12, aman = [260, 1400], fov = 45, pindah = .8, margin = 1.06 }) {
  const cam = S.camera, sc = new THREE.PerspectiveCamera(fov, W / H, .05, 300), warn = [];
  // ---- compile: each entry gets a start time (line start, or the spoken keyword `kata`) ----
  const E = daftar.map(e => {
    const L = tl.lines[e.baris]; if (!L) throw new Error(`baris ${e.baris} tidak ada di naskah`);
    const lw = tl.words.filter(w => w.line === e.baris);
    const at = kata => { if (!kata) return L.start; const w = lw.find(w => norm(w.w).startsWith(norm(kata))); if (!w) { warn.push(`kata "${kata}" tidak ditemukan di baris ${e.baris}`); return L.start; } return w.s; };
    return { ...e, at, t0: at(e.kata) - lead };
  }).sort((a, b) => a.t0 - b.t0);
  E[0].t0 = 0;
  E.forEach((e, i) => {
    e.t1 = i < E.length - 1 ? E[i + 1].t0 : tl.duration + 1;
    e.fokus ??= E[i - 1]?.fokus ?? [];  e.arah ??= E[i - 1]?.arah ?? 'serong';
    e.dir = V(...(typeof e.arah === 'string' ? ARAH[e.arah] : e.arah)).normalize();
    e.lab = (e.label || []).map(([tgt, text, kata]) => ({ tgt, text, ta: Math.max(e.t0, e.at(kata) - lead) }));
  });
  if (!E.some(e => e.fokus.length)) warn.push('tidak ada fokus di adegan manapun');
  window.__peringatan = warn;
  // objects whose visibility/alpha is controlled by the lists
  const reg = new Set(), muncul = new Set(), aliran = new Set();
  E.forEach(e => { [...(e.redup || []), ...(e.hilang || [])].forEach(o => reg.add(o)); (e.muncul || []).forEach(o => { reg.add(o); muncul.add(o); }); (e.aliran || []).forEach(o => aliran.add(o)); });
  const alpha = (o, e) => e.hilang?.includes(o) ? 0 : e.redup?.includes(o) ? .22 : muncul.has(o) ? (e.muncul?.includes(o) ? 1 : 0) : 1;
  const idx = t => { let k = 0; E.forEach((e, i) => { if (t >= e.t0) k = i; }); return k; };

  // ---- auto camera: smallest distance at which every corner of the focus objects sits inside the safe area ----
  const box = list => { const b = new THREE.Box3(); for (const o of list) { o.updateWorldMatrix(true, true); b.union(new THREE.Box3().setFromObject(o)); } return b; };
  const corners = b => { const a = []; for (const x of [b.min.x, b.max.x]) for (const y of [b.min.y, b.max.y]) for (const z of [b.min.z, b.max.z]) a.push(V(x, y, z)); return a; };
  const ndcC = 1 - 2 * ((aman[0] + aman[1]) / 2) / H, tanH = Math.tan(fov * Math.PI / 360);
  function place(c, dir, d) {
    sc.position.copy(c).addScaledVector(dir, d); sc.lookAt(c); sc.updateMatrixWorld();
    const up = V().setFromMatrixColumn(sc.matrixWorld, 1), s = -ndcC * d * tanH;   // shift so the centre lands mid safe-area
    sc.position.addScaledVector(up, s); const look = c.clone().addScaledVector(up, s); sc.lookAt(look); sc.updateMatrixWorld(); return look;
  }
  const px = p => { const q = p.clone().project(sc); return [(q.x + 1) * W / 2, (1 - q.y) * H / 2, q.z]; };
  const fits = cs => cs.every(p => { const [x, y, z] = px(p); return z < 1 && x > 70 && x < W - 70 && y > aman[0] && y < aman[1]; });
  function pose(e) {
    const b = box(e.fokus), c = b.getCenter(V()), cs = corners(b); let lo = .3, hi = 80;
    for (let k = 0; k < 24; k++) { const m = (lo + hi) / 2; place(c, e.dir, m); fits(cs) ? hi = m : lo = m; }
    const look = place(c, e.dir, hi * margin * (e.jarak ?? 1)); return { pos: sc.position.clone(), look };
  }
  window.__titikCek = E.map(e => clamp(Math.max(e.t0 + .9, ...e.lab.map(l => l.ta + .5)), e.t0 + .4, Math.min(e.t1 - .05, tl.duration - .05)));

  function update(t) {
    const k = idx(t), e = E[k], p = E[k - 1] || e, ua = ease(clamp((t - e.t0) / .4));
    let P = pose(e);
    const u = ease(clamp((t - e.t0) / pindah));
    if (k && u < 1) { const q = pose(p); P = { pos: q.pos.lerp(P.pos, u), look: q.look.lerp(P.look, u) }; }
    if (cam.fov !== fov) { cam.fov = fov; cam.updateProjectionMatrix(); }
    cam.position.copy(P.pos).add(V(Math.sin(t * .7) * .004, Math.sin(t * .9) * .003, 0).multiplyScalar(P.pos.distanceTo(P.look)));
    cam.lookAt(P.look); cam.updateMatrixWorld();
    for (const o of reg) { const a = alpha(o, p) + (alpha(o, e) - alpha(o, p)) * ua; if (Math.abs((o.userData.aa ?? -1) - a) > .01) { ghost(o, a); o.userData.aa = a; } }
    for (const f of aliran) f.update(t, !!e.aliran?.includes(f));
    e.aksi?.(t, clamp((t - e.t0) / 1), e);
  }

  // ---- overlay: title, highlight frame, auto-placed name tags ----
  const tagW = (c, s) => { c.font = '700 46px Poppins'; return c.measureText(s).width + 50; };
  function tag(c, ax, ay, tx, ty, w, text, u) {
    const side = tx > ax ? 1 : -1; c.save(); c.globalAlpha = u; c.lineCap = 'round';
    for (const [lw, col] of [[13, '#141414'], [6, '#fff']]) { c.lineWidth = lw; c.strokeStyle = col; c.beginPath(); c.moveTo(tx - side * w / 2, ty); c.lineTo(ax, ay); c.stroke(); }
    c.beginPath(); c.arc(ax, ay, 13, 0, 7); c.fillStyle = '#ffd83d'; c.fill(); c.lineWidth = 5; c.strokeStyle = '#141414'; c.stroke();
    c.beginPath(); c.roundRect(tx - w / 2, ty - 40, w, 80, 24); c.fillStyle = '#fff'; c.fill(); c.lineWidth = 7; c.stroke();
    c.fillStyle = '#141414'; c.font = '700 46px Poppins'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(text, tx, ty + 3); c.restore();
  }
  function overlay(c, t) {
    cam.updateMatrixWorld(); sc.copy(cam); sc.updateMatrixWorld();
    const e = E[idx(t)], out = Math.min(1, Math.max(0, (e.t1 - t) / .2)), issues = [];
    if (e.judul) judul(c, e.judul, clamp((t - e.t0) / .3) * out);
    // fokus must be inside the frame
    const cs = corners(box(e.fokus)).map(px);
    if (cs.some(([x, y, z]) => z >= 1 || x < 20 || x > W - 20 || y < aman[0] - 30 || y > aman[1] + 30)) issues.push('fokus keluar dari bingkai aman');
    // highlight frame around the thing being talked about
    if (e.sorot) { const xs = corners(box([].concat(e.sorot))).map(px), x0 = Math.min(...xs.map(a => a[0])) - 24, x1 = Math.max(...xs.map(a => a[0])) + 24, y0 = Math.min(...xs.map(a => a[1])) - 24, y1 = Math.max(...xs.map(a => a[1])) + 24, k = .5 + .5 * Math.sin(t * 7);
      c.save(); c.globalAlpha = clamp((t - e.t0) / .3) * out; c.lineWidth = 12 + k * 4; c.strokeStyle = '#141414'; c.beginPath(); c.roundRect(x0, y0, x1 - x0, y1 - y0, 28); c.stroke(); c.lineWidth = 6; c.strokeStyle = '#ffd83d'; c.stroke(); c.restore(); }
    // name tags: anchor on the object, tag pushed outward, stacked without overlap
    const items = e.lab.filter(l => t >= l.ta).map(l => {
      const w = l.tgt.isObject3D ? box([l.tgt]).getCenter(V()) : typeof l.tgt === 'function' ? l.tgt() : V(...l.tgt), [ax, ay, z] = px(w);
      if (z >= 1 || ax < 0 || ax > W || ay < 0 || ay > H) { issues.push(`label "${l.text}" di luar layar`); return null; }
      return { l, ax, ay, w: tagW(c, l.text), u: clamp((t - l.ta) / .25) * out };
    }).filter(Boolean).sort((a, b) => a.ay - b.ay);
    let prev = aman[0] + 20;
    for (const it of items) {
      const side = it.ax < W / 2 ? -1 : 1; it.tx = clamp(it.ax + side * (it.w / 2 + 120), it.w / 2 + 30, W - it.w / 2 - 30);
      it.ty = Math.max(it.ay, prev + 100); prev = it.ty;
    }
    for (let i = items.length - 1; i >= 0; i--) { const lim = i === items.length - 1 ? aman[1] - 30 : items[i + 1].ty - 100; if (items[i].ty > lim) items[i].ty = lim; }
    for (const it of items) { if (it.ty < aman[0] - 40) issues.push(`label "${it.l.text}" tidak muat`); tag(c, it.ax, it.ay, it.tx, it.ty, it.w, it.l.text, it.u); }
    window.__lapor = { t, baris: e.baris, masalah: issues };
  }
  const shots = [{ start: 0, cam: [{ t: 0, pos: [0, 1, 5], look: [0, 1, 0] }, { t: 1, pos: [0, 1, 5], look: [0, 1, 0] }] }];
  const entriDi = t => E[idx(t)];
  return { shots, update, overlay, baris: t => entriDi(t).baris, mulai: b => (E.find(e => e.baris === b) || E[0]).t0, entri: entriDi };
}
