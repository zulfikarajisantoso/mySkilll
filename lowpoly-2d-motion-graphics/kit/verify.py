#!/usr/bin/env python3
"""Verify a rendered MP4 honestly:  python verify.py final.mp4 [--audio narration.wav] [--size 1080x1920] [--fps 30] [--sheet out.png]
Checks: file exists & non-empty, one video + one audio stream, resolution, fps, duration vs audio, decodable frames at 8 points."""
import argparse, json, os, subprocess, sys
import numpy as np, cv2


def probe(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', p], capture_output=True, text=True)
    return json.loads(r.stdout)


def verify(mp4, expect=(1080, 1920, 30), audio=None, sheet=None):
    rep = dict(file=mp4, ok=True, problems=[])
    if not os.path.exists(mp4) or os.path.getsize(mp4) < 10000:
        rep['ok'] = False; rep['problems'].append('missing or tiny file'); return rep
    j = probe(mp4); v = [s for s in j['streams'] if s['codec_type'] == 'video']; a = [s for s in j['streams'] if s['codec_type'] == 'audio']
    if len(v) != 1: rep['problems'].append('need exactly 1 video stream')
    if len(a) != 1: rep['problems'].append('need exactly 1 audio stream')
    if v:
        v = v[0]; fps = eval(v['r_frame_rate'])
        rep.update(codec=v['codec_name'], width=v['width'], height=v['height'], fps=round(fps, 2), pix_fmt=v.get('pix_fmt'), frames=v.get('nb_frames'))
        if (v['width'], v['height']) != tuple(expect[:2]): rep['problems'].append(f"size {v['width']}x{v['height']} != {expect[:2]}")
        if abs(fps - expect[2]) > 0.01: rep['problems'].append(f'fps {fps} != {expect[2]}')
        if v.get('pix_fmt') != 'yuv420p': rep['problems'].append('pix_fmt is not yuv420p')
    dur = float(j['format']['duration']); rep['duration'] = round(dur, 3); rep['size_mb'] = round(os.path.getsize(mp4) / 1e6, 2)
    if a: rep['audio_codec'] = a[0]['codec_name']
    if audio:
        r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'default=nw=1:nk=1', audio], capture_output=True, text=True)
        ad = float(r.stdout.strip()); rep['audio_source_duration'] = ad
        if dur + 0.05 < ad: rep['problems'].append(f'video {dur:.2f}s shorter than audio {ad:.2f}s')
    cap = cv2.VideoCapture(mp4); n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); imgs = []
    for k in range(8):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int((n - 2) * k / 7)); ok, f = cap.read()
        if not ok: rep['problems'].append(f'cannot decode frame near {k}/7'); continue
        imgs.append(f)
    if sheet and imgs:
        th = [cv2.resize(i, (270, int(270 * i.shape[0] / i.shape[1]))) for i in imgs]
        cv2.imwrite(sheet, np.hstack(th[:4]) if len(th) < 5 else np.vstack([np.hstack(th[:4]), np.hstack(th[4:8])])); rep['sheet'] = sheet
    rep['ok'] = not rep['problems']
    return rep


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('mp4'); ap.add_argument('--audio'); ap.add_argument('--size', default='1080x1920')
    ap.add_argument('--fps', type=float, default=30); ap.add_argument('--sheet'); a = ap.parse_args()
    w, h = map(int, a.size.split('x')); r = verify(a.mp4, (w, h, a.fps), a.audio, a.sheet)
    print(json.dumps(r, indent=1)); sys.exit(0 if r['ok'] else 1)
