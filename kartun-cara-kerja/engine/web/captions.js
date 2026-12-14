// captions.js — 1–2 word captions like the reference ("sawah", "lapak Pak").
const clean = w => w.replace(/[.,!?;:"“”()…]/g, '').replace(/—|–/g, '');

// group words into chunks of max 2 words / ~14 chars; a new line always starts a new chunk
let _chunks;
function chunks(tl, maxWords = 2, maxChars = 14) {
  if (_chunks) return _chunks;
  const out = []; let cur = null;
  for (const w of tl.words) {
    const txt = clean(w.w); if (!txt) continue;
    const fits = cur && cur.line === w.line && cur.n < maxWords && (cur.text + ' ' + txt).length <= maxChars && !/[.,!?]$/.test(cur.raw);
    if (fits) { cur.text += ' ' + txt; cur.e = w.e; cur.n++; cur.raw = w.w; }
    else { cur = { text: txt, s: w.s, e: w.e, n: 1, line: w.line, raw: w.w }; out.push(cur); }
  }
  out.forEach((c, i) => { const nx = out[i + 1]; c.end = nx ? Math.min(nx.s, c.e + .5) : c.e + .5; });
  return (_chunks = out);
}

export function drawCaption(ctx, tl, t, style = {}) {
  const c = chunks(tl, style.maxWords || 2, style.maxChars || 14).find(c => t >= c.s - .03 && t < c.end);
  if (!c) return;
  const size = style.size || 92, y = style.y || 1530;
  const pop = Math.min(1, (t - c.s + .03) / .08); // tiny pop-in
  ctx.save();
  ctx.translate(540, y); ctx.scale(.9 + .1 * pop, .9 + .1 * pop);
  ctx.font = `700 ${size}px Poppins, sans-serif`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.lineJoin = 'round';
  ctx.shadowColor = 'rgba(0,0,0,.55)'; ctx.shadowBlur = 18; ctx.shadowOffsetY = 4;
  ctx.strokeStyle = 'rgba(0,0,0,.85)'; ctx.lineWidth = size * .14; ctx.strokeText(c.text, 0, 0);
  ctx.shadowColor = 'transparent';
  ctx.fillStyle = style.color || '#ffffff'; ctx.fillText(c.text, 0, 0);
  ctx.restore();
}

export function drawWatermark(ctx, text) {
  ctx.save(); ctx.font = '700 34px Poppins, sans-serif'; ctx.fillStyle = 'rgba(255,255,255,.9)';
  ctx.shadowColor = 'rgba(0,0,0,.5)'; ctx.shadowBlur = 6; ctx.fillText(text, 90, 170); ctx.restore();
}
