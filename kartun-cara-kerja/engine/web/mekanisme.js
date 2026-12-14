// mekanisme.js — helpers for "how does it work" scenes: studio set, parts, cutaway, explode, signal flow, labels.
import { THREE, mesh, ink, clamp, ease } from './core.js';
export { ease, clamp };

// bright, clean studio so the object is the star
export function studio(S, P, { top = '#8fc3e8', mid = '#cfe6f2', bottom = '#f6ead2', floor = '#d9c9a3' } = {}) {
  S.light({ sky: '#ffffff', ground: '#a89878', sun: '#fff4dc', sunPos: [-6, 12, 9], hemi: 1.5, sunI: 1.6 });
  S.add(P.sky({ top, mid, bottom })); S.add(P.ground({ color: floor }));
}
// rounded slab with ink outline, centred on origin (w=x, h=y, d=z)
export function rbox(w, h, d, color, r = .08, line = .012) {
  const s = new THREE.Shape(), x = -w / 2, y = -h / 2;
  s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + h - r);
  s.quadraticCurveTo(x + w, y + h, x + w - r, y + h); s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r);
  s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
  const g = new THREE.ExtrudeGeometry(s, { depth: d, bevelEnabled: false }); g.translate(0, 0, -d / 2);
  const out = new THREE.Group(), m = mesh(g, color); out.add(m);
  if (line) { const e = new THREE.LineSegments(new THREE.EdgesGeometry(g, 30), new THREE.LineBasicMaterial({ color: '#1d1a1a' })); e.userData.isEdge = true; m.add(e); }
  return out;
}
export function cyl(r, h, color, line = .012) { const g = new THREE.Group(); g.add(mesh(new THREE.CylinderGeometry(r, r, h, 28), color)); return ink(g, line); }
// cutaway / x-ray: alpha 1 = solid, 0 = gone. Materials are cloned so other objects are unaffected.
export function ghost(obj, alpha) {
  obj.traverse(o => {
    if (o.userData.isInk) { o.visible = alpha > .95; return; }
    if (!o.material) return;
    if (!o.userData.own) { o.material = o.material.clone(); o.userData.own = true; }
    Object.assign(o.material, { transparent: alpha < 1, opacity: alpha, depthWrite: alpha > .95 }); o.visible = alpha > .01;
  });
}
// exploded view: items = [[object, [dx,dy,dz]], ...], u = 0 assembled … 1 exploded
export function explode(items, u) {
  for (const [o, d] of items) { o.userData.home ??= o.position.clone(); o.position.copy(o.userData.home).addScaledVector(new THREE.Vector3(...d), ease(clamp(u))); }
}
// glowing dots travelling along a path (electricity, data, water, force)
export function flow(points, { color = '#ffd21f', n = 6, size = .06, speed = .5 } = {}) {
  const curve = new THREE.CatmullRomCurve3(points.map(p => new THREE.Vector3(...p)), false, 'catmullrom', .1);
  const group = new THREE.Group(), m = new THREE.MeshBasicMaterial({ color, depthTest: false });
  const dots = Array.from({ length: n }, () => { const d = new THREE.Mesh(new THREE.SphereGeometry(size, 12, 8), m); d.renderOrder = 9; group.add(d); return d; });
  group.visible = false;
  return { group, update(t, on = true) { group.visible = on; dots.forEach((d, i) => d.position.copy(curve.getPointAt((t * speed + i / n) % 1))); } };
}
// expanding rings travelling from a to b (infrared, radio, sound)
export function waves(a, b, { color = '#ff3b5c', n = 4, r = .18, speed = .8 } = {}) {
  const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), group = new THREE.Group();
  const rings = Array.from({ length: n }, () => { const q = new THREE.Mesh(new THREE.TorusGeometry(r, r * .12, 8, 32), new THREE.MeshBasicMaterial({ color })); q.lookAt(B.clone().sub(A)); group.add(q); return q; });
  group.visible = false;
  return { group, update(t, on = true) { group.visible = on; rings.forEach((q, i) => { const u = (t * speed + i / n) % 1; q.position.lerpVectors(A, B, u); q.scale.setScalar(.5 + u); }); } };
}
// progress 0..1 since line i started (dur seconds). Tie every motion to this, never to absolute time.
export const sejak = (tl, i, t, dur = .8) => clamp((t - tl.lines[i].start) / dur);

// ---- 2D overlay ----
function teks(c, s, x, y, size, color) {
  c.font = `700 ${size}px Poppins`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round';
  c.lineWidth = size * .2; c.strokeStyle = '#141414'; c.strokeText(s, x, y); c.fillStyle = color; c.fillText(s, x, y);
}
export function judul(c, text, u = 1, { y = 210, size = 76, color = '#ffd83d' } = {}) {
  if (u <= 0) return; c.save(); c.globalAlpha = u;
  c.font = `700 ${size}px Poppins`; const s = Math.min(size, size * 960 / c.measureText(text).width);
  teks(c, text, 540, y, s, color); c.restore();
}
// name tag with a leader line to a 3D point. at = [x,y,z] or Object3D. to = tag position on screen [x,y]
export function label(c, camera, at, text, to, u = 1) {
  if (u <= 0) return;
  const v = at.isObject3D ? at.getWorldPosition(new THREE.Vector3()) : new THREE.Vector3(...at); v.project(camera);
  const px = (v.x + 1) * 540, py = (1 - v.y) * 960, [x, y] = to;
  c.save(); c.globalAlpha = u; c.lineCap = 'round';
  for (const [w, col] of [[13, '#141414'], [6, '#fff']]) { c.lineWidth = w; c.strokeStyle = col; c.beginPath(); c.moveTo(x, y); c.lineTo(px, py); c.stroke(); }
  c.beginPath(); c.arc(px, py, 13, 0, 7); c.fillStyle = '#ffd83d'; c.fill(); c.lineWidth = 5; c.strokeStyle = '#141414'; c.stroke();
  c.font = '700 46px Poppins'; const w = c.measureText(text).width + 50;
  c.beginPath(); c.roundRect(x - w / 2, y - 40, w, 80, 24); c.fillStyle = '#fff'; c.fill(); c.lineWidth = 7; c.stroke();
  c.fillStyle = '#141414'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(text, x, y + 3); c.restore();
}
