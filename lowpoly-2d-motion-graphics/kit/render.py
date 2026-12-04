#!/usr/bin/env python3
"""Generic renderer for scene modules.

A scene module (e.g. src/scenes.py) must export
    SCENES = [(name, start_s, end_s, draw_fn), ...]      draw_fn(cv, t_local, duration)
    CONFIG = dict(transition='shard'|'fade'|'cut', tw0=0.15, tw1=0.40, fps=30)    (optional)

Commands
    render.py check  --scenes S --audio A --script script.txt validate timeline vs audio + example-leak check
    render.py test   --scenes S --work W  T1 T2 ...           PNGs + contact sheet at given seconds
    render.py build  --scenes S --audio A --script script.txt --out F.mp4 --work W [--chunk 800] [--fade-out 0.3]
                                                              DETACHED chunked render + concat + mux + verify
    render.py status --work W                                 progress of a detached build
    render.py frames --scenes S --f0 N --f1 M --out part.mp4  (internal)

Why detached + chunked: tool sessions kill child processes when the call returns and cap calls at ~300 s."""
import argparse, importlib.util, json, math, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np, cv2
from lpkit import W, H, Cv, shard_wipe, e_io


def load_scenes(path):
    path = os.path.abspath(path)
    sys.path.insert(0, os.path.dirname(path))
    spec = importlib.util.spec_from_file_location('user_scenes', path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    cfg = dict(transition='shard', tw0=0.15, tw1=0.40, fps=30); cfg.update(getattr(m, 'CONFIG', {}))
    return m.SCENES, cfg


def scene_frame(S, i, T):
    n, a, b, fn = S[i]
    cv = Cv(); fn(cv, max(0.0, T - a), b - a)
    return cv.im


def frame(S, cfg, T):
    mode, tw0, tw1 = cfg['transition'], cfg['tw0'], cfg['tw1']
    if mode != 'cut':
        for i in range(1, len(S)):
            a = S[i][1]
            if a - tw0 <= T < a + tw1:
                p = (T - (a - tw0)) / (tw0 + tw1)
                A, B = scene_frame(S, i - 1, T), scene_frame(S, i, T)
                if mode == 'fade':
                    q = e_io(p); return cv2.addWeighted(A, 1 - q, B, q, 0)
                out = np.empty_like(A); shard_wipe(out, A, B, p); return out
    for i, (n, a, b, fn) in enumerate(S):
        if a <= T < b: return scene_frame(S, i, T)
    return scene_frame(S, len(S) - 1, T)


def audio_duration(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'default=nw=1:nk=1', p], capture_output=True, text=True)
    return float(r.stdout.strip())


def check(S, cfg, audio=None):
    ok = True
    if abs(S[0][1]) > 1e-6: print('ERROR: first scene must start at 0'); ok = False
    for (n, a, b, _), (n2, a2, b2, _) in zip(S[:-1], S[1:]):
        if abs(b - a2) > 1e-6: print(f'ERROR: gap/overlap between "{n}" ({b}) and "{n2}" ({a2})'); ok = False
    for n, a, b, _ in S:
        if b - a < 0.8: print(f'WARN: scene "{n}" is only {b - a:.2f}s (shorter than transition window?)')
    total = S[-1][2]
    if audio:
        ad = audio_duration(audio)
        print(f'video {total:.2f}s  audio {ad:.2f}s')
        if total + 1e-6 < ad: print('ERROR: video shorter than audio (would cut narration)'); ok = False
        elif total - ad > 2.0: print('WARN: video is >2s longer than audio')
    print('OK' if ok else 'FAILED', f'{len(S)} scenes, {total:.2f}s, {int(round(total * cfg["fps"]))} frames')
    return ok


def contact_sheet(imgs, path, cols=6, tw=270):
    th = int(tw * H / W)
    ims = [cv2.resize(i, (tw, th)) for i in imgs]
    while len(ims) % cols: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(path, np.vstack([np.hstack(ims[i:i + cols]) for i in range(0, len(ims), cols)]))


def cmd_test(a):
    S, cfg = load_scenes(a.scenes); os.makedirs(a.work, exist_ok=True)
    imgs = []
    for T in a.times:
        t0 = time.time(); f = frame(S, cfg, T); imgs.append(f)
        cv2.imwrite(os.path.join(a.work, f'test_{T:07.2f}.png'), f)
        print(f'{T:7.2f}s  {time.time() - t0:.2f}s/frame')
    contact_sheet(imgs, os.path.join(a.work, 'test_sheet.png'))
    print('sheet:', os.path.join(a.work, 'test_sheet.png'))


def cmd_frames(a):
    S, cfg = load_scenes(a.scenes); fps = cfg['fps']
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(fps),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', a.out], stdin=subprocess.PIPE)
    for f in range(a.f0, a.f1):
        p.stdin.write(frame(S, cfg, f / fps).tobytes())
    p.stdin.close(); p.wait()


def write_status(work, **kw):
    path = os.path.join(work, 'status.json')
    st = json.load(open(path)) if os.path.exists(path) else {}
    st.update(kw); st['updated'] = time.strftime('%H:%M:%S')
    json.dump(st, open(path, 'w'), indent=1)


def cmd_job(a):
    S, cfg = load_scenes(a.scenes); fps = cfg['fps']
    nfr = int(round(S[-1][2] * fps)); work = a.work
    chunks = [(i, min(i + a.chunk, nfr)) for i in range(0, nfr, a.chunk)]
    parts = []
    t0 = time.time()
    write_status(work, state='rendering', total_frames=nfr, chunks=len(chunks), done_chunks=0)
    try:
        for k, (f0, f1) in enumerate(chunks):
            out = os.path.join(work, f'part_{f0:06d}.mp4')
            subprocess.run([sys.executable, __file__, 'frames', '--scenes', a.scenes, '--f0', str(f0), '--f1', str(f1), '--out', out], check=True)
            parts.append(out); write_status(work, done_chunks=k + 1, elapsed=round(time.time() - t0))
        lst = os.path.join(work, 'list.txt')
        open(lst, 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
        write_status(work, state='muxing')
        vid = S[-1][2]
        af = f'apad=whole_dur={vid:.3f}'
        if a.fade_out > 0:
            ad = audio_duration(a.audio); af = f'afade=t=out:st={ad - a.fade_out:.3f}:d={a.fade_out},' + af
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a.audio,
                        '-filter_complex', f'[1:a]{af}[a]', '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
                        '-movflags', '+faststart', a.out], check=True)
        write_status(work, state='verifying')
        import verify
        rep = verify.verify(a.out, expect=(W, H, fps), audio=a.audio, sheet=os.path.join(work, 'verify_sheet.png'))
        write_status(work, state='done' if rep['ok'] else 'verify_failed', report=rep, elapsed=round(time.time() - t0))
    except Exception as e:
        write_status(work, state='error', error=repr(e))
        raise


def leak(scenes, script):
    cmd = [sys.executable, os.path.join(HERE, 'leak_check.py'), scenes] + (['--script', script] if script else [])
    r = subprocess.run(cmd, capture_output=True, text=True); print(r.stdout.strip()); return r.returncode == 0


def cmd_build(a):
    os.makedirs(a.work, exist_ok=True)
    if not a.allow_leak and not leak(a.scenes, a.script):
        print('Build blocked: content from the reference examples leaked into this project. Re-derive it from the NEW script (or --allow-leak if intentional).'); sys.exit(1)
    if os.path.exists(os.path.join(a.work, 'status.json')): os.remove(os.path.join(a.work, 'status.json'))
    S, cfg = load_scenes(a.scenes)
    if not check(S, cfg, a.audio): sys.exit(1)
    log = open(os.path.join(a.work, 'build.log'), 'w')
    cmd = [sys.executable, __file__, '_job', '--scenes', os.path.abspath(a.scenes), '--audio', os.path.abspath(a.audio),
           '--out', os.path.abspath(a.out), '--work', os.path.abspath(a.work), '--chunk', str(a.chunk), '--fade-out', str(a.fade_out)]
    if a.inline:
        subprocess.run(cmd, check=True); return
    subprocess.Popen(cmd, stdout=log, stderr=log, stdin=subprocess.DEVNULL, start_new_session=True)
    print('build started in background. Poll with:  render.py status --work', a.work)


def cmd_status(a):
    p = os.path.join(a.work, 'status.json')
    print(open(p).read() if os.path.exists(p) else 'no status yet')
    lg = os.path.join(a.work, 'build.log')
    if os.path.exists(lg) and os.path.getsize(lg): print('--- build.log tail ---'); print(''.join(open(lg).readlines()[-8:]))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    for name in ('check', 'test', 'build', '_job', 'frames', 'status'):
        s = sp.add_parser(name)
        s.add_argument('--scenes'); s.add_argument('--audio'); s.add_argument('--out'); s.add_argument('--work', default='render')
        s.add_argument('--chunk', type=int, default=800); s.add_argument('--fade-out', type=float, default=0.0)
        s.add_argument('--f0', type=int); s.add_argument('--f1', type=int); s.add_argument('--inline', action='store_true'); s.add_argument('--script'); s.add_argument('--allow-leak', action='store_true')
        if name == 'test': s.add_argument('times', nargs='+', type=float)
    a = ap.parse_args()
    if a.cmd == 'check':
        S, cfg = load_scenes(a.scenes); ok = check(S, cfg, a.audio); ok = leak(a.scenes, a.script) and ok; sys.exit(0 if ok else 1)
    {'test': cmd_test, 'build': cmd_build, '_job': cmd_job, 'frames': cmd_frames, 'status': cmd_status}[a.cmd](a)
