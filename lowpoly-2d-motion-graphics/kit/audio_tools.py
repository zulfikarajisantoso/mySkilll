#!/usr/bin/env python3
"""Narration timing without speech-to-text.

    python audio_tools.py narration.wav                       # probe + speech segments (pauses)
    python audio_tools.py narration.wav --script script.txt   # + proposed clause timings (+ rate sanity warnings)
    python audio_tools.py narration.wav --script script.txt --anchor 9=30.36 --anchor 12=37.17 --json out.json

How it works: ffmpeg silencedetect -> speech segments; script -> clauses (split at . , ? ! ... : ;) -> syllable estimate;
clause boundaries are placed by proportional speech time. ANCHORS (clause_index=start_seconds) pin clauses you can
recognise from the audio (an isolated short word like "Kenapa?" is perfect) and make the alignment far more accurate.

LABEL EVERYTHING AS ESTIMATED. Never present proposed timings as exact."""
import argparse, json, re, subprocess, sys


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(wav):
    r = run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_name,sample_rate,channels', '-of', 'json', wav])
    j = json.loads(r.stdout)
    st = (j.get('streams') or [{}])[0]
    return dict(duration=float(j['format']['duration']), codec=st.get('codec_name'), sample_rate=st.get('sample_rate'), channels=st.get('channels'))


def speech_segments(wav, noise_db=-35, min_sil=0.3):
    """Return (segments, silences) as lists of (start, end) in seconds. Uses ffmpeg only (works with odd WAV headers)."""
    dur = probe(wav)['duration']
    r = run(['ffmpeg', '-hide_banner', '-i', wav, '-af', f'silencedetect=noise={noise_db}dB:d={min_sil}', '-f', 'null', '-'])
    sil, cur = [], None
    for line in r.stderr.splitlines():
        m = re.search(r'silence_start: (-?[\d.]+)', line)
        if m: cur = max(0.0, float(m.group(1)))
        m = re.search(r'silence_end: ([\d.]+)', line)
        if m:
            sil.append((cur if cur is not None else 0.0, float(m.group(1)))); cur = None
    if cur is not None: sil.append((cur, dur))
    segs, pos = [], 0.0
    for a, b in sil:
        if a - pos > 0.05: segs.append((round(pos, 2), round(a, 2)))
        pos = b
    if dur - pos > 0.05: segs.append((round(pos, 2), round(dur, 2)))
    return segs, sil


def split_clauses(text):
    text = re.sub(r'\s+', ' ', text.replace('\u2026', '...')).strip()
    parts = re.split(r'(?<=[.,?!;:])\s+|\.\.\.\s*', text)
    return [p.strip() for p in parts if p and p.strip(' .,?!;:')]


def syllables(s):
    return max(1, len(re.findall(r'[aeiouyAEIOUY]+', s)))


class Speech:
    """cumulative speech-time helpers"""
    def __init__(self, segs): self.segs = segs
    def cum(self, t):
        c = 0.0
        for a, b in self.segs:
            if t >= b: c += b - a
            elif t > a: c += t - a
        return c
    def at(self, target):
        c = 0.0
        for a, b in self.segs:
            if c + (b - a) >= target: return a + target - c
            c += b - a
        return self.segs[-1][1]


def align(clauses, segs, anchors=None):
    """-> list of dict(start,end,syl,text) ; also returns interval rate warnings"""
    sp = Speech(segs)
    syl = [syllables(c) for c in clauses]
    pts = [(0, segs[0][0])] + sorted((anchors or {}).items()) + [(len(clauses), segs[-1][1])]
    out, warns = [None] * len(clauses), []
    for (ci, ta), (cj, tb) in zip(pts[:-1], pts[1:]):
        if cj <= ci: continue
        s0, s1 = sp.cum(ta), sp.cum(tb)
        tot = sum(syl[ci:cj]); acc = 0
        for k in range(ci, cj):
            st = sp.at(s0 + (s1 - s0) * acc / tot); acc += syl[k]
            en = sp.at(s0 + (s1 - s0) * acc / tot)
            out[k] = dict(i=k, start=round(st, 2), end=round(en, 2), syl=syl[k], text=clauses[k])
        rate = tot / max(0.01, s1 - s0)
        if rate < 3.5 or rate > 9.5:
            warns.append(f'clauses {ci}-{cj - 1} ({ta:.1f}s-{tb:.1f}s): implied {rate:.1f} syl/s is outside 3.5-9.5. '
                         'Anchors may be wrong, the script may not match the audio, or the audio may be truncated/extended.')
    return out, warns


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('wav'); ap.add_argument('--script'); ap.add_argument('--noise', type=float, default=-35)
    ap.add_argument('--min-sil', type=float, default=0.3); ap.add_argument('--anchor', action='append', default=[])
    ap.add_argument('--json'); a = ap.parse_args()
    info = probe(a.wav)
    print(f"duration {info['duration']:.2f}s  codec {info['codec']}  {info['sample_rate']} Hz  ch {info['channels']}")
    segs, sil = speech_segments(a.wav, a.noise, a.min_sil)
    print(f'\nSPEECH SEGMENTS ({len(segs)}), leading silence {segs[0][0]:.2f}s, trailing {info["duration"] - segs[-1][1]:.2f}s')
    for i, (s, e) in enumerate(segs):
        gap = f'  (pause before: {s - segs[i - 1][1]:.2f}s)' if i else ''
        print(f'  {i:2d}  {s:7.2f} - {e:7.2f}  ({e - s:4.1f}s){gap}')
    res = None
    if a.script:
        clauses = split_clauses(open(a.script, encoding='utf-8').read())
        anchors = {int(k.split('=')[0]): float(k.split('=')[1]) for k in a.anchor}
        res, warns = align(clauses, segs, anchors)
        total = sum(syllables(c) for c in clauses); sp = sum(e - s for s, e in segs)
        print(f'\nCLAUSE TIMINGS (ESTIMATED)  {len(clauses)} clauses, ~{total} syllables, {sp:.1f}s speech, avg {total / sp:.1f} syl/s')
        for r in res: print(f"  {r['i']:2d} {r['start']:7.2f}-{r['end']:7.2f}  {r['text'][:70]}")
        last = res[-1]
        if last['end'] - last['start'] < last['syl'] / 11:
            warns.append(f"LAST clause only gets {last['end'] - last['start']:.1f}s for ~{last['syl']} syllables: "
                         'the WAV is probably TRUNCATED (or the script has extra text). Tell the user; do not invent narration.')
        for w in warns: print('WARNING:', w)
    if a.json:
        json.dump(dict(info=info, segments=segs, clauses=res), open(a.json, 'w'), ensure_ascii=False, indent=1)
        print('wrote', a.json)


if __name__ == '__main__':
    main()
