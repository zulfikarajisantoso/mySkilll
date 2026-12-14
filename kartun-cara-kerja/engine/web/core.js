// core.js — renderer, toon materials, ink outlines, timeline, camera shots.
import * as THREE from './three.module.min.js';
export { THREE };

// ---------- math helpers ----------
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const ease = t => t * t * (3 - 2 * t);
export const easeIO = t => (t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
// deterministic random (same video every render)
export function rng(seed = 1) { let s = seed >>> 0 || 1; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }
// smooth noise for handheld drift
export function noise1(t, seed = 0) {
  return Math.sin(t * 1.3 + seed) * .5 + Math.sin(t * 2.7 + seed * 2.1) * .3 + Math.sin(t * 5.1 + seed * 3.7) * .2;
}
// keyframes: [{t, v:[...]}] with t in 0..1 (fraction of shot) → interpolated array
export function kf(keys, t, fn = easeIO) {
  if (t <= keys[0].t) return keys[0].v.slice();
  for (let i = 1; i < keys.length; i++) {
    const a = keys[i - 1], b = keys[i];
    if (t <= b.t) { const u = fn((t - a.t) / (b.t - a.t || 1)); return a.v.map((x, j) => lerp(x, b.v[j], u)); }
  }
  return keys[keys.length - 1].v.slice();
}

// ---------- toon look ----------
let _grad;
export function toonGradient() {
  if (_grad) return _grad;
  const d = new Uint8Array([110, 110, 110, 255, 185, 185, 185, 255, 255, 255, 255, 255]);
  _grad = new THREE.DataTexture(d, 3, 1, THREE.RGBAFormat);
  _grad.minFilter = _grad.magFilter = THREE.NearestFilter; _grad.needsUpdate = true;
  return _grad;
}
const _mats = new Map();
export function mat(color, opts = {}) {
  const key = color + JSON.stringify(opts);
  if (_mats.has(key)) return _mats.get(key);
  const m = new THREE.MeshToonMaterial({ color, gradientMap: toonGradient(), ...opts });
  _mats.set(key, m); return m;
}
const _inkMats = new Map();
function inkMat(w, color) {
  const k = w + color; if (_inkMats.has(k)) return _inkMats.get(k);
  const m = new THREE.MeshBasicMaterial({ color, side: THREE.BackSide });
  m.onBeforeCompile = sh => {
    sh.vertexShader = sh.vertexShader.replace('#include <begin_vertex>',
      `vec3 transformed = position + normalize(normal) * ${w.toFixed(4)};`);
  };
  m.customProgramCacheKey = () => 'ink' + w;
  _inkMats.set(k, m); return m;
}
// add an inverted-hull ink outline (the hand-drawn black line look)
export function ink(obj, w = 0.03, color = '#1d1a1a') {
  const list = [];
  obj.traverse(o => { if (o.isMesh && !o.isInstancedMesh && !o.userData.noInk && !o.userData.isInk) list.push(o); });
  for (const o of list) {
    const h = new THREE.Mesh(o.geometry, inkMat(w, color));
    h.userData.isInk = true; h.castShadow = false; h.receiveShadow = false;
    o.add(h);
  }
  return obj;
}
export function mesh(geo, color, opts = {}) {
  const m = new THREE.Mesh(geo, mat(color, opts.mat || {}));
  m.castShadow = opts.cast ?? true; m.receiveShadow = opts.receive ?? true;
  if (opts.pos) m.position.set(...opts.pos);
  if (opts.rot) m.rotation.set(...opts.rot);
  if (opts.scale) Array.isArray(opts.scale) ? m.scale.set(...opts.scale) : m.scale.setScalar(opts.scale);
  return m;
}

// ---------- stage ----------
export class Stage {
  constructor(canvas, project) {
    this.project = project;
    this.W = project.width || 1080; this.H = project.height || 1920;
    this.renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
    this.renderer.setPixelRatio(1); this.renderer.setSize(this.W, this.H, false);
    this.renderer.shadowMap.enabled = true; this.renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    this.renderer.outputColorSpace = THREE.SRGBColorSpace;
    this.scene = new THREE.Scene();
    this.camera = new THREE.PerspectiveCamera(50, this.W / this.H, 0.1, 600);
    this.updaters = []; this.characters = [];
    this.light();
  }
  light({ sky = '#cfe4ff', ground = '#8a7a5a', sun = '#fff1d6', sunPos = [30, 40, 20], hemi = 1.2, sunI = 2.2 } = {}) {
    if (this._lights) this._lights.forEach(l => this.scene.remove(l));
    const h = new THREE.HemisphereLight(sky, ground, hemi);
    const d = new THREE.DirectionalLight(sun, sunI);
    d.position.set(...sunPos); d.castShadow = true;
    d.shadow.mapSize.set(2048, 2048);
    const c = d.shadow.camera; c.left = -40; c.right = 40; c.top = 40; c.bottom = -40; c.far = 200;
    d.shadow.bias = -0.0006; d.shadow.normalBias = 0.03;
    this.scene.add(h, d); this._lights = [h, d]; this.sun = d;
    return this;
  }
  fog(color = '#e9d8e6', near = 25, far = 140) { this.scene.fog = new THREE.Fog(color, near, far); return this; }
  add(...objs) { objs.forEach(o => this.scene.add(o)); return objs[0]; }
  onUpdate(fn) { this.updaters.push(fn); }
}

// ---------- timeline: words + lines → seconds ----------
export function buildTimeline(project, words) {
  const lines = project.lines.map((l, i) => ({ ...l, i, start: Infinity, end: 0 }));
  for (const w of words) {
    const L = lines[w.line]; if (!L) continue;
    L.start = Math.min(L.start, w.s); L.end = Math.max(L.end, w.e);
  }
  lines.forEach((L, i) => { if (!isFinite(L.start)) { L.start = i ? lines[i - 1].end : 0; L.end = L.start + .5; } });
  const duration = Math.max(...lines.map(l => l.end)) + (project.tail ?? 0.6);
  return {
    lines, words, duration,
    lineAt(t) { return lines.find(l => t >= l.start - 0.05 && t <= l.end + 0.1) || null; },
  };
}

// resolve a shot's [start,end] from seconds or line indexes
export function resolveShots(shots, tl) {
  const out = shots.map(s => ({ ...s }));
  out.forEach((s, i) => {
    if (s.line !== undefined) {
      const [a, b] = Array.isArray(s.line) ? s.line : [s.line, s.line];
      s.start = s.start ?? (i === 0 ? 0 : tl.lines[a].start - 0.15);
    }
  });
  out.forEach((s, i) => { s.start = s.start ?? (i ? out[i - 1].end : 0); });
  out.forEach((s, i) => { s.end = s.end ?? (i < out.length - 1 ? out[i + 1].start : tl.duration); });
  out[0].start = 0; out[out.length - 1].end = Math.max(out[out.length - 1].end, tl.duration);
  return out;
}

// camera: shot.cam = [{t:0, pos:[x,y,z], look:[x,y,z], fov?}, {t:1, ...}]
export function applyCamera(stage, shot, t) {
  const u = clamp((t - shot.start) / Math.max(0.001, shot.end - shot.start));
  const keys = shot.cam;
  const p = kf(keys.map(k => ({ t: k.t, v: k.pos })), u, shot.ease || easeIO);
  const l = kf(keys.map(k => ({ t: k.t, v: k.look })), u, shot.ease || easeIO);
  const f = kf(keys.map(k => ({ t: k.t, v: [k.fov ?? 50] })), u)[0];
  const hand = shot.handheld ?? 0.04; // subtle drift like a phone camera
  p[0] += noise1(t * .7, 1) * hand; p[1] += noise1(t * .6, 2) * hand; l[0] += noise1(t * .5, 3) * hand * .6;
  stage.camera.position.set(...p); stage.camera.lookAt(...l);
  if (stage.camera.fov !== f) { stage.camera.fov = f; stage.camera.updateProjectionMatrix(); }
}
