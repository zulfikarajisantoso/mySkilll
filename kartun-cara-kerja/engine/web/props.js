// props.js — low-poly toon props for Indonesian village scenes.
// Every function returns a THREE.Group (or Mesh). Position it yourself: obj.position.set(x,y,z).
// Units: 1 = 1 metre. Characters are ~1.7 tall. +y is up.
import { THREE, mat, mesh, ink, rng } from './core.js';

const G = () => new THREE.Group();
export const PAL = {
  ink: '#1d1a1a', soil: '#8a4a2c', soilDark: '#6b3620', grass: '#7f9a4f', grassDark: '#5f7a3a',
  leaf: '#7b8a5c', leafDark: '#5d6b45', trunk: '#6a4a33', wall: '#efe6d6', roof: '#b5643f',
  rice: '#c9b86a', riceGreen: '#8fae4c', asphalt: '#5b5d61', concrete: '#c9c4bb', red: '#d8321f',
  orange: '#c8572a', wood: '#a8692f', hay: '#e6b84a', zinc: '#9aa3ad', brick: '#b5603f',
};

// ---------- sky + clouds ----------
export function sky({ top = '#8f7fc4', mid = '#d9b3d6', bottom = '#f6e2c8', r = 400 } = {}) {
  const geo = new THREE.SphereGeometry(r, 32, 16);
  const m = new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { top: { value: new THREE.Color(top) }, mid: { value: new THREE.Color(mid) }, bot: { value: new THREE.Color(bottom) } },
    vertexShader: 'varying vec3 vp; void main(){ vp = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }',
    fragmentShader: `uniform vec3 top,mid,bot; varying vec3 vp;
      void main(){ float h = vp.y; vec3 c = h>0.15 ? mix(mid,top,smoothstep(.15,.6,h)) : mix(bot,mid,smoothstep(-.05,.15,h));
      gl_FragColor = vec4(c,1.);
      #include <colorspace_fragment>
      }`,
  });
  const s = new THREE.Mesh(geo, m); s.renderOrder = -1; s.userData.noInk = true; return s;
}
export function cloud({ seed = 1, size = 8, color = '#ffffff' } = {}) {
  const g = G(), r = rng(seed);
  const m = new THREE.MeshBasicMaterial({ color, transparent: true, opacity: .92, fog: false });
  for (let i = 0; i < 6; i++) {
    const s = size * (0.35 + r() * 0.35);
    const b = new THREE.Mesh(new THREE.IcosahedronGeometry(s, 1), m);
    b.position.set((r() - .5) * size * 1.8, r() * size * .3, (r() - .5) * size * .6);
    b.scale.y = .6; g.add(b);
  }
  return g;
}

// ---------- ground ----------
export function ground({ size = 300, color = PAL.grass } = {}) {
  const m = mesh(new THREE.PlaneGeometry(size, size), color, { cast: false, rot: [-Math.PI / 2, 0, 0] });
  m.userData.noInk = true; return m;
}

// ---------- vegetation ----------
export function tree({ seed = 1, h = 6, crown = 2.6, color = PAL.leaf } = {}) {
  const g = G(), r = rng(seed);
  g.add(mesh(new THREE.CylinderGeometry(.14, .22, h, 6), PAL.trunk, { pos: [0, h / 2, 0] }));
  const n = 3 + Math.floor(r() * 3);
  for (let i = 0; i < n; i++) {
    const s = crown * (0.55 + r() * .45);
    const b = mesh(new THREE.IcosahedronGeometry(s, 0), i % 2 ? color : PAL.leafDark, { mat: { flatShading: true } });
    b.position.set((r() - .5) * crown * 1.3, h + (r() - .3) * crown * .8, (r() - .5) * crown * 1.3);
    b.rotation.set(r() * 3, r() * 3, r() * 3); g.add(b);
  }
  return ink(g, .05);
}
export function palm({ seed = 1, h = 8 } = {}) {
  const g = G(), r = rng(seed);
  const trunk = mesh(new THREE.CylinderGeometry(.12, .2, h, 6), PAL.trunk, { pos: [0, h / 2, 0], rot: [0, 0, (r() - .5) * .15] });
  g.add(trunk);
  for (let i = 0; i < 7; i++) {
    const leaf = mesh(new THREE.ConeGeometry(.35, 3.2, 4), PAL.leafDark, { mat: { flatShading: true } });
    const a = i / 7 * Math.PI * 2;
    leaf.position.set(Math.cos(a) * 1.3, h - .3, Math.sin(a) * 1.3);
    leaf.rotation.set(Math.sin(a) * 1.9, 0, -Math.cos(a) * 1.9); leaf.scale.z = .25; g.add(leaf);
  }
  return ink(g, .03);
}
export function bush({ seed = 1, s = .8 } = {}) {
  const g = G(), r = rng(seed);
  for (let i = 0; i < 3; i++) {
    const b = mesh(new THREE.IcosahedronGeometry(s * (.6 + r() * .4), 0), PAL.grassDark, { mat: { flatShading: true } });
    b.position.set((r() - .5) * s * 1.5, s * .5, (r() - .5) * s); g.add(b);
  }
  return ink(g, .03);
}

// ---------- rice field (sawah) ----------
// stage: 'tanah' (bare soil), 'tunas' (young), 'hijau' (green), 'kuning' (ready to harvest)
export function sawah({ w = 20, d = 20, stage = 'tunas', rows = 0.45, seed = 1 } = {}) {
  const g = G(), r = rng(seed);
  const soil = mesh(new THREE.BoxGeometry(w, .2, d), PAL.soil, { pos: [0, .1, 0], cast: false });
  soil.userData.noInk = true; g.add(soil);
  if (stage === 'tanah') return g;
  const H = { tunas: .25, hijau: .6, kuning: .75 }[stage] || .3;
  const C = { tunas: '#d8c79a', hijau: PAL.riceGreen, kuning: PAL.rice }[stage] || PAL.rice;
  const geo = new THREE.ConeGeometry(.07, H, 4); geo.translate(0, H / 2, 0);
  const nx = Math.floor(w / rows), nz = Math.floor(d / .35);
  const im = new THREE.InstancedMesh(geo, mat(C), nx * nz);
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), sc = new THREE.Vector3();
  let k = 0;
  for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) {
    v.set(-w / 2 + rows / 2 + i * rows + (r() - .5) * .05, .2, -d / 2 + .2 + j * .35 + (r() - .5) * .08);
    e.set((r() - .5) * .3, r() * 3, (r() - .5) * .3); q.setFromEuler(e);
    const s = .8 + r() * .4; sc.set(s, s, s);
    im.setMatrixAt(k++, m4.compose(v, q, sc));
  }
  im.castShadow = false; im.receiveShadow = true; g.add(im);
  return g;
}
// pematang: grassy dike path between plots
export function pematang({ len = 40, w = 1.2, h = .35 } = {}) {
  const g = G();
  const b = mesh(new THREE.BoxGeometry(w, h, len), PAL.grass, { pos: [0, h / 2, 0] });
  g.add(b); ink(g, .02);
  const geo = new THREE.ConeGeometry(.05, .18, 3); geo.translate(0, .09, 0);
  const n = Math.floor(len * w * 14), r = rng(7);
  const im = new THREE.InstancedMesh(geo, mat(PAL.grassDark), n), m4 = new THREE.Matrix4();
  for (let i = 0; i < n; i++) im.setMatrixAt(i, m4.makeTranslation((r() - .5) * w, h, (r() - .5) * len));
  im.castShadow = false; g.add(im);
  return g;
}
export function jerami({ r = 1.1 } = {}) { // yellow straw / harvest pile
  const m = mesh(new THREE.SphereGeometry(r, 10, 6, 0, Math.PI * 2, 0, Math.PI / 2), PAL.hay, { mat: { flatShading: true } });
  m.scale.y = .55; return ink(m, .03);
}
export function orangSawah() { // scarecrow
  const g = G();
  g.add(mesh(new THREE.CylinderGeometry(.04, .04, 1.8, 5), PAL.wood, { pos: [0, .9, 0] }));
  g.add(mesh(new THREE.CylinderGeometry(.03, .03, 1.2, 5), PAL.wood, { pos: [0, 1.4, 0], rot: [0, 0, Math.PI / 2] }));
  g.add(mesh(new THREE.BoxGeometry(.5, .5, .2), '#b04a3a', { pos: [0, 1.25, 0] }));
  g.add(mesh(new THREE.SphereGeometry(.17, 8, 6), '#e8d3a8', { pos: [0, 1.75, 0] }));
  g.add(mesh(new THREE.ConeGeometry(.38, .2, 10), PAL.hay, { pos: [0, 1.92, 0] })); // caping hat
  return ink(g, .02);
}

// ---------- buildings ----------
export function rumah({ w = 6, d = 5, h = 2.8, wall = PAL.wall, roof = PAL.roof, seed = 1 } = {}) {
  const g = G();
  g.add(mesh(new THREE.BoxGeometry(w, h, d), wall, { pos: [0, h / 2, 0] }));
  const rg = new THREE.CylinderGeometry(0, d * .72, 1.6, 4, 1); rg.rotateY(Math.PI / 4);
  const rf = mesh(rg, roof, { mat: { flatShading: true }, pos: [0, h + .8, 0], scale: [w / d * 1.05, 1, 1.05] });
  g.add(rf);
  const dark = '#3c2e28';
  g.add(mesh(new THREE.BoxGeometry(.9, 1.9, .05), dark, { pos: [0, .95, d / 2 + .03] }));
  for (const x of [-w / 3, w / 3]) g.add(mesh(new THREE.BoxGeometry(.9, .8, .05), '#5d7f95', { pos: [x, 1.6, d / 2 + .03] }));
  return ink(g, .04);
}
export function warung({ w = 3, color = '#3e8a5a' } = {}) { // small kiosk/stall
  const g = G();
  g.add(mesh(new THREE.BoxGeometry(w, 1, 1.2), PAL.wood, { pos: [0, .5, 0] }));
  for (const x of [-w / 2 + .1, w / 2 - .1]) g.add(mesh(new THREE.BoxGeometry(.1, 2.4, .1), PAL.wood, { pos: [x, 1.2, -.5] }));
  g.add(mesh(new THREE.BoxGeometry(w + .4, .1, 1.8), color, { pos: [0, 2.4, 0], rot: [.15, 0, 0] }));
  return ink(g, .03);
}
export function tembokBata({ len = 10, h = 2 } = {}) {
  return ink(mesh(new THREE.BoxGeometry(len, h, .25), PAL.brick, { pos: [0, h / 2, 0] }), .03);
}
export function pagarSeng({ len = 12, h = 2.4 } = {}) { // corrugated zinc fence
  const g = G(), n = Math.floor(len / .3);
  for (let i = 0; i < n; i++)
    g.add(mesh(new THREE.BoxGeometry(.3, h, .05), i % 2 ? PAL.zinc : '#8b949e', { pos: [-len / 2 + i * .3, h / 2, (i % 2) * .04], receive: true }));
  return g;
}

// ---------- road ----------
export function jalan({ len = 80, w = 6 } = {}) {
  const g = G();
  const a = mesh(new THREE.BoxGeometry(w, .06, len), PAL.asphalt, { pos: [0, .03, 0], cast: false }); a.userData.noInk = true; g.add(a);
  for (let z = -len / 2; z < len / 2; z += 4)
    g.add(Object.assign(mesh(new THREE.BoxGeometry(.15, .01, 2), '#eeeeee', { pos: [0, .065, z + 1], cast: false }), { userData: { noInk: true } }));
  return g;
}
// trotoar with black/white kerb stripes (like Indonesian roadside)
export function trotoar({ len = 30, w = 2.5 } = {}) {
  const g = G();
  const t = mesh(new THREE.BoxGeometry(w, .25, len), PAL.concrete, { pos: [0, .125, 0] }); t.userData.noInk = true; g.add(t);
  for (let z = -len / 2, i = 0; z < len / 2; z += .8, i++)
    g.add(mesh(new THREE.BoxGeometry(.3, .3, .8), i % 2 ? '#f2f2f2' : '#1f1f1f', { pos: [-w / 2 - .15, .15, z + .4] }));
  return g;
}
export function tiangListrik({ h = 8 } = {}) {
  const g = G();
  g.add(mesh(new THREE.CylinderGeometry(.1, .14, h, 6), '#9c9c9c', { pos: [0, h / 2, 0] }));
  g.add(mesh(new THREE.BoxGeometry(1.6, .1, .1), '#7a7a7a', { pos: [0, h - .5, 0] }));
  return ink(g, .02);
}
// cables between pole tops: points = [[x,y,z],...]
export function kabel(points, sag = .6) {
  const g = G(), m = new THREE.LineBasicMaterial({ color: '#2a2a2a' });
  for (let i = 1; i < points.length; i++) {
    const a = new THREE.Vector3(...points[i - 1]), b = new THREE.Vector3(...points[i]);
    const mid = a.clone().lerp(b, .5); mid.y -= sag;
    const c = new THREE.QuadraticBezierCurve3(a, mid, b);
    g.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(c.getPoints(16)), m));
  }
  return g;
}
export function papanNama({ text = 'TAMBAL BAN', color = '#1f5fa8' } = {}) {
  const g = G();
  g.add(mesh(new THREE.BoxGeometry(.08, 2, .08), '#777', { pos: [0, 1, 0] }));
  const c = document.createElement('canvas'); c.width = 512; c.height = 256;
  const x = c.getContext('2d'); x.fillStyle = color; x.fillRect(0, 0, 512, 256);
  x.fillStyle = '#fff'; x.font = 'bold 72px Poppins, sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle';
  x.fillText(text, 256, 128, 480);
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace;
  const p = new THREE.Mesh(new THREE.BoxGeometry(1.4, .7, .05), [mat('#ddd'), mat('#ddd'), mat('#ddd'), mat('#ddd'), new THREE.MeshToonMaterial({ map: tex }), mat('#ddd')]);
  p.position.y = 2.2; g.add(p); return ink(g, .02);
}

// ---------- small props ----------
export function ban({ r = .45 } = {}) { // tyre
  return ink(mesh(new THREE.TorusGeometry(r, r * .3, 8, 16), '#1c1c1c'), .015);
}
export function kompresor() {
  const g = G();
  g.add(mesh(new THREE.CylinderGeometry(.35, .35, 1.3, 14), PAL.red, { pos: [0, .45, 0], rot: [0, 0, Math.PI / 2] }));
  g.add(mesh(new THREE.BoxGeometry(.6, .45, .5), '#2b2b2b', { pos: [-.2, 1, 0] }));
  g.add(mesh(new THREE.CylinderGeometry(.25, .25, .1, 12), '#3a3a3a', { pos: [.35, 1, 0], rot: [Math.PI / 2, 0, 0] }));
  return ink(g, .025);
}
export function bangku({ w = .6, h = .5 } = {}) { // wooden stool
  const g = G();
  g.add(mesh(new THREE.BoxGeometry(w, .06, w * .8), PAL.wood, { pos: [0, h, 0] }));
  for (const [x, z] of [[-1, -1], [1, -1], [-1, 1], [1, 1]])
    g.add(mesh(new THREE.BoxGeometry(.05, h, .05), PAL.wood, { pos: [x * (w / 2 - .05), h / 2, z * (w * .4 - .05)] }));
  return ink(g, .015);
}
export function payung({ r = 2.2, color = PAL.orange, h = 2.5 } = {}) {
  const g = G();
  g.add(mesh(new THREE.CylinderGeometry(.04, .04, h, 6), '#555', { pos: [0, h / 2, 0] }));
  g.add(mesh(new THREE.ConeGeometry(r, .7, 8), color, { mat: { flatShading: true }, pos: [0, h + .2, 0] }));
  return ink(g, .03);
}
export function meja({ w = 1.4, d = .8, h = .75 } = {}) {
  const g = G();
  g.add(mesh(new THREE.BoxGeometry(w, .06, d), PAL.wood, { pos: [0, h, 0] }));
  for (const [x, z] of [[-1, -1], [1, -1], [-1, 1], [1, 1]])
    g.add(mesh(new THREE.BoxGeometry(.06, h, .06), PAL.wood, { pos: [x * (w / 2 - .05), h / 2, z * (d / 2 - .05)] }));
  return ink(g, .015);
}
export function motor({ color = '#c0392b' } = {}) { // simple scooter
  const g = G();
  for (const z of [-.6, .6]) { const w = ban({ r: .28 }); w.position.set(0, .28, z); w.rotation.y = Math.PI / 2; g.add(w); }
  g.add(mesh(new THREE.BoxGeometry(.35, .35, 1.1), color, { pos: [0, .55, 0] }));
  g.add(mesh(new THREE.BoxGeometry(.3, .12, .6), '#222', { pos: [0, .8, -.15] }));
  g.add(mesh(new THREE.BoxGeometry(.6, .05, .05), '#333', { pos: [0, 1.05, .6] }));
  g.add(mesh(new THREE.BoxGeometry(.06, .5, .06), '#333', { pos: [0, .8, .6] }));
  return ink(g, .02);
}
export function gerobak({ color = '#2f7f9e' } = {}) { // street food cart
  const g = G();
  g.add(mesh(new THREE.BoxGeometry(1.6, .9, .8), color, { pos: [0, .9, 0] }));
  g.add(mesh(new THREE.BoxGeometry(1.6, .05, .8), '#ddd', { pos: [0, 1.85, 0] }));
  for (const x of [-.75, .75]) g.add(mesh(new THREE.BoxGeometry(.05, .9, .05), '#888', { pos: [x, 1.4, .35] }));
  for (const x of [-.6, .6]) { const w = ban({ r: .22 }); w.position.set(x, .22, .42); g.add(w); }
  return ink(g, .02);
}

// ---------- animated: smoke / steam ----------
// returns {group, update(t)}; register with stage.onUpdate(s.update)
let _smokeTex;
function smokeTex() {
  if (_smokeTex) return _smokeTex;
  const c = document.createElement('canvas'); c.width = c.height = 128;
  const x = c.getContext('2d'), gr = x.createRadialGradient(64, 64, 4, 64, 64, 64);
  gr.addColorStop(0, 'rgba(255,255,255,.9)'); gr.addColorStop(.5, 'rgba(255,255,255,.45)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
  x.fillStyle = gr; x.fillRect(0, 0, 128, 128);
  return (_smokeTex = new THREE.CanvasTexture(c));
}
export function asap({ n = 14, rise = 7, spread = 1.2, size = 2.5, seed = 3, opacity = .75 } = {}) {
  const g = G(), r = rng(seed), parts = [];
  for (let i = 0; i < n; i++) {
    const m = new THREE.SpriteMaterial({ map: smokeTex(), transparent: true, depthWrite: false, opacity });
    const s = new THREE.Sprite(m); g.add(s);
    parts.push({ s, off: r(), dx: (r() - .5) * spread, dz: (r() - .5) * spread });
  }
  const update = t => {
    for (const p of parts) {
      const u = (t * .12 + p.off) % 1;
      p.s.position.set(p.dx + u * 1.5, u * rise, p.dz);
      p.s.scale.setScalar(size * (.4 + u * 1.4));
      p.s.material.opacity = opacity * Math.sin(u * Math.PI);
    }
  };
  update(0);
  return { group: g, update };
}
