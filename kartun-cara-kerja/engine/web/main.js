// main.js — loads the project (/p/...), builds the scene, renders frame t on demand.
import { THREE, Stage, buildTimeline, resolveShots, applyCamera } from './core.js';
import * as props from './props.js';
import { Karakter } from './chars.js';
import { drawCaption, drawWatermark } from './captions.js';

const J = async u => { const r = await fetch(u); if (!r.ok) throw new Error(u + ' ' + r.status); return r.json(); };
const project = await J('/p/project.json');
const words = await J('/p/audio/words.json');
let env = { fps: 30, v: [] }; try { env = await J('/p/audio/env.json'); } catch (e) { }
await document.fonts.load('700 80px Poppins');

const stage = new Stage(document.getElementById('gl'), project);
const tl = buildTimeline(project, words);
const ui = document.getElementById('ui').getContext('2d');

// let the scene know the cast before it builds
const cast = {};
for (const [id, look] of Object.entries(project.characters || {})) cast[id] = new Karakter(stage, id, look);

const sceneMod = await import('/p/scene.js?' + Date.now());
const built = await sceneMod.build({ stage, THREE, props, cast, tl, project, Karakter });
const shots = resolveShots(built.shots, tl);

function mouthAt(t) {
  if (!env.v.length) return (Math.sin(t * 22) * .5 + .5) * .8; // no envelope: generic flap
  const i = Math.floor(t * env.fps); return env.v[Math.min(env.v.length - 1, Math.max(0, i))] || 0;
}

function frame(t) {
  const shot = shots.find(s => t >= s.start && t < s.end) || shots[shots.length - 1];
  applyCamera(stage, shot, t);
  const line = tl.lineAt(t);
  for (const u of stage.updaters) u(t, { shot, line });
  built.update?.(t, { shot, line, cast });
  for (const c of stage.characters) {
    const talking = line && line.speaker === c.id && t >= line.start && t <= line.end;
    c.frame(t, talking ? mouthAt(t) : 0);
  }
  stage.renderer.render(stage.scene, stage.camera);
  ui.clearRect(0, 0, 1080, 1920);
  if (project.watermark) drawWatermark(ui, project.watermark);
  if (project.captions !== false) drawCaption(ui, tl, t, project.captionStyle);
  built.overlay?.(ui, t, { shot, line });
}

window.__duration = tl.duration;
window.__fps = project.fps || 30;
window.__frame = t => { frame(t); return true; };
window.__ready = true;

// ---- preview mode: open http://localhost:PORT/?preview ----
if (location.search.includes('preview')) {
  document.body.classList.add('preview');
  const fit = () => document.documentElement.style.setProperty('--k', Math.min(innerWidth / 1080, (innerHeight - 40) / 1920));
  fit(); addEventListener('resize', fit);
  const audio = new Audio('/p/' + (project.voice || 'audio/voice.wav'));
  const seek = document.getElementById('seek'), tc = document.getElementById('tc');
  seek.max = tl.duration;
  document.getElementById('play').onclick = () => audio.paused ? audio.play() : audio.pause();
  seek.oninput = () => { audio.currentTime = +seek.value; };
  const loop = () => { const t = audio.currentTime; frame(t); seek.value = t; tc.textContent = t.toFixed(2); requestAnimationFrame(loop); };
  loop();
}
