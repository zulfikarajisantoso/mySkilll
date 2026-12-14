#!/usr/bin/env python3
"""align.py — time every script word against the external voice-over.

Usage (run inside the project folder):
  python align.py                 # voice from project.json ("voice", default audio/voice.wav)
  python align.py --dummy         # no voice yet: even pacing, for drafting shots
Writes audio/words.json  [{w, s, e, line}]  and  audio/env.json  {fps, v:[mouth 0..1 per frame]}.
Captions always use the SCRIPT spelling; whisper only supplies the timing.
"""
import json, re, sys, subprocess, difflib, os
import numpy as np

proj = json.load(open('project.json'))
FPS = proj.get('fps', 30)
voice = proj.get('voice', 'audio/voice.wav')
lang = proj.get('language', 'id')

script = []  # (word, line_index)
for i, L in enumerate(proj['lines']):
    for w in L['text'].split():
        script.append((w, i))
norm = lambda w: re.sub(r"[^\w]", "", w.lower())

def dummy():
    out, t = [], 0.4
    for i, L in enumerate(proj['lines']):
        for w in L['text'].split():
            d = 0.16 + 0.055 * len(norm(w))
            out.append({'w': w, 's': round(t, 3), 'e': round(t + d, 3), 'line': i}); t += d + 0.04
        t += 0.45
    return out

def load_pcm(path, sr=16000):
    raw = subprocess.run(['ffmpeg', '-v', 'quiet', '-i', path, '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768, sr

def envelope(pcm, sr):
    hop = sr // FPS
    n = len(pcm) // hop
    rms = np.array([np.sqrt(np.mean(pcm[i*hop:(i+1)*hop] ** 2)) for i in range(n)])
    if rms.max() > 0:
        rms = rms / np.percentile(rms[rms > 0], 95)
    v = np.clip((rms - 0.12) * 1.4, 0, 1)
    v = np.convolve(v, [0.25, 0.5, 0.25], 'same')
    return [round(float(x), 3) for x in v]

def align():
    from faster_whisper import WhisperModel
    size = os.environ.get('WHISPER_MODEL', 'small')
    model = WhisperModel(size, device='auto', compute_type='int8')
    prompt = ' '.join(w for w, _ in script)[:800]
    segs, _ = model.transcribe(voice, language=lang, word_timestamps=True, initial_prompt=prompt, vad_filter=True)
    heard = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    a = [norm(w) for w, _ in script]; b = [norm(w) for w, _, _ in heard]
    times = [None] * len(script)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            times[blk.a + k] = heard[blk.b + k][1:]
    # fill unmatched words by interpolating between known neighbours
    known = [i for i, x in enumerate(times) if x]
    if not known:
        sys.exit('Alignment failed: no script words were recognised. Check project.json language and the voice file.')
    for i in range(len(times)):
        if times[i]: continue
        p = max([k for k in known if k < i], default=None); n = min([k for k in known if k > i], default=None)
        s0 = times[p][1] if p is not None else max(0, times[n][0] - 0.3)
        s1 = times[n][0] if n is not None else s0 + 0.4
        gap = [k for k in range(len(times)) if (p is None or k > p) and (n is None or k < n)]
        j = gap.index(i); step = (s1 - s0) / len(gap)
        times[i] = (s0 + j * step, s0 + (j + 1) * step)
    miss = len(script) - len(known)
    if miss: print(f'note: {miss}/{len(script)} words interpolated (whisper heard them differently)')
    return [{'w': w, 's': round(t[0], 3), 'e': round(t[1], 3), 'line': i} for (w, i), t in zip(script, times)]

def by_pauses():
    """No whisper model available: spread words over the voiced parts, snapping line ends to real pauses."""
    pcm, sr = load_pcm(voice); hop = sr // 100
    rms = np.array([np.sqrt(np.mean(pcm[i:i+hop] ** 2)) for i in range(0, len(pcm) - hop, hop)])
    on = rms > max(0.008, np.percentile(rms, 95) * 0.08)
    idx = np.flatnonzero(on)
    if not len(idx): sys.exit('Voice file is silent.')
    segs = [[idx[0], idx[0]]]
    for i in idx[1:]:
        if i - segs[-1][1] > 18: segs.append([i, i])
        else: segs[-1][1] = i
    segs = [(a / 100, (b + 1) / 100) for a, b in segs]
    total = sum(b - a for a, b in segs)
    ends = np.cumsum([b - a for a, b in segs])
    nL = len(proj['lines'])
    size = [sum(len(norm(w)) + 1 for w, j in script if j == i) for i in range(nL)]
    cuts, prev = [], 0.0
    for i in range(nL - 1):
        want = total * sum(size[:i+1]) / sum(size)
        near = [e for e in ends[:-1] if e > prev + 0.3 and abs(e - want) < 1.2]
        prev = min(near, key=lambda e: abs(e - want)) if near else max(want, prev + 0.3)
        cuts.append(prev)
    bounds = [0.0] + cuts + [total]
    def real(v, start):
        acc = 0
        for a, b in segs:
            d = b - a
            if v < acc + d or (not start and v <= acc + d + 1e-6): return a + v - acc
            acc += d
        return segs[-1][1]
    out = []
    for i in range(nL):
        ws = [w for w, j in script if j == i]; L = [len(norm(w)) + 1 for w in ws]; v = bounds[i]
        for w, l in zip(ws, L):
            d = (bounds[i+1] - bounds[i]) * l / sum(L)
            out.append({'w': w, 's': round(float(real(v, True)), 3), 'e': round(float(real(v + d, False)), 3), 'line': i}); v += d
    print('note: timing estimated from pauses (approximate, check captions)')
    return out

os.makedirs('audio', exist_ok=True)
if '--dummy' in sys.argv or not os.path.exists(voice):
    if not os.path.exists(voice): print(f'no {voice} yet → dummy timing')
    words = dummy(); env = {'fps': FPS, 'v': []}
else:
    try:
        words = align()
    except (Exception, SystemExit) as e:
        print(f'whisper unavailable ({type(e).__name__}), using pause-based timing')
        words = by_pauses()
    pcm, sr = load_pcm(voice); env = {'fps': FPS, 'v': envelope(pcm, sr)}
json.dump(words, open('audio/words.json', 'w'), ensure_ascii=False, indent=0)
json.dump(env, open('audio/env.json', 'w'))
for i, L in enumerate(proj['lines']):
    ws = [w for w in words if w['line'] == i]
    print(f"L{i:<2} {ws[0]['s']:6.2f}-{ws[-1]['e']:6.2f}  {L.get('speaker','-'):<8} {L['text'][:50]}")
