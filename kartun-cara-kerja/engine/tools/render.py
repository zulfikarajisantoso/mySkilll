#!/usr/bin/env python3
"""render.py — render a project folder to MP4 with headless Chromium (Playwright).

  python render.py <project>                  full render → <project>/<name>.mp4
  python render.py <project> --stills 1,4.5   JPG stills → <project>/stills/
  python render.py <project> --preview        live preview in your browser (with voice)
Env: WORKERS (parallel browsers, default 4), QUALITY=draft (540x960), MAX_SECONDS=3 (test a short bit),
     GL=swiftshader (no GPU), HEADLESS=0 (show the browser window if headless WebGL is slow on your GPU).
"""
import sys, os, json, threading, subprocess, tempfile, shutil, base64, functools
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from multiprocessing import Pool

ENGINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(ENGINE, 'web')

class H(SimpleHTTPRequestHandler):
    proj = None
    def translate_path(self, path):
        p = path.split('?')[0].split('#')[0]
        if p.startswith('/p/'): return os.path.join(self.proj, p[3:])
        return os.path.join(WEB, p.lstrip('/') or 'index.html')
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store'); super().end_headers()
    def log_message(self, *a): pass

def serve(proj, port=0):
    H.proj = proj
    httpd = ThreadingHTTPServer(('127.0.0.1', port), H)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, httpd.server_address[1]

def open_page(p, url):
    gl = os.environ.get('GL', 'gpu')  # GL=swiftshader on machines/servers without a GPU (much slower)
    args = ['--ignore-gpu-blocklist', '--enable-gpu-rasterization']
    if gl == 'swiftshader': args += ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']
    b = p.chromium.launch(headless=os.environ.get('HEADLESS', '1') == '1', args=args)
    pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
    pg.goto(url)
    try:
        pg.wait_for_function('window.__ready === true', timeout=60000)
    except Exception:
        sys.exit('Page failed to load:\n' + '\n'.join(errs))
    return b, pg

GRAB = """() => { const o=document.createElement('canvas'); o.width=%d; o.height=%d; const x=o.getContext('2d');
  x.drawImage(document.getElementById('gl'),0,0,o.width,o.height); x.drawImage(document.getElementById('ui'),0,0,o.width,o.height);
  return o.toDataURL('image/jpeg',0.93).split(',')[1]; }"""

def worker(args):
    url, frames, fps, out, w, h = args
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b, pg = open_page(p, url)
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(fps), '-i', '-',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for i in frames:
            pg.evaluate(f'window.__frame({i / fps})')
            ff.stdin.write(base64.b64decode(pg.evaluate(GRAB % (w, h))))
        ff.stdin.close(); ff.wait(); b.close()
    return out

def main():
    proj = os.path.abspath(sys.argv[1]); name = os.path.basename(proj.rstrip('/'))
    cfg = json.load(open(os.path.join(proj, 'project.json')))
    httpd, port = serve(proj, 8765 if '--preview' in sys.argv else 0)
    url = f'http://127.0.0.1:{port}/'
    if '--preview' in sys.argv:
        print(f'Preview: {url}?preview   (Ctrl+C to stop)')
        try: threading.Event().wait()
        except KeyboardInterrupt: return
    from playwright.sync_api import sync_playwright
    draft = os.environ.get('QUALITY') == 'draft'
    w, h = (540, 960) if draft else (1080, 1920)
    with sync_playwright() as p:
        b, pg = open_page(p, url)
        dur, fps = pg.evaluate('window.__duration'), pg.evaluate('window.__fps')
        if '--cek' in sys.argv:  # one still per scene entry + automatic framing/label report
            ts = pg.evaluate('window.__titikCek') or []
            os.makedirs(os.path.join(proj, 'stills'), exist_ok=True); bad = 0
            for i, t in enumerate(ts):
                pg.evaluate(f'window.__frame({t})'); rep = pg.evaluate('window.__lapor')
                open(os.path.join(proj, 'stills', f'cek_{i:02d}.jpg'), 'wb').write(base64.b64decode(pg.evaluate(GRAB % (w, h))))
                bad += bool(rep['masalah']); print(f"[{i:02d}] t={t:5.2f} baris {rep['baris']}: " + ('OK' if not rep['masalah'] else '; '.join(rep['masalah'])))
            for m in pg.evaluate('window.__peringatan || []'): print('PERINGATAN:', m); bad += 1
            sd = os.path.join(proj, 'stills')
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '1', '-i', sd + '/cek_%02d.jpg', '-vf', f'scale=270:480,tile=6x{max(1, -(-len(ts) // 6))}', '-frames:v', '1', sd + '/cek_sheet.jpg'])
            print('lembar: stills/cek_sheet.jpg ·', 'ADA MASALAH, perbaiki scene.js' if bad else 'semua OK'); b.close(); return
        if '--stills' in sys.argv:
            ts = [float(x) for x in sys.argv[sys.argv.index('--stills') + 1].split(',')]
            os.makedirs(os.path.join(proj, 'stills'), exist_ok=True)
            for t in ts:
                pg.evaluate(f'window.__frame({t})')
                f = os.path.join(proj, 'stills', f'{t:06.2f}.jpg')
                open(f, 'wb').write(base64.b64decode(pg.evaluate(GRAB % (w, h)))); print(f)
            b.close(); return
        b.close()
    if '--resume' in sys.argv:  # one browser, stops after BUDGET seconds; run again until it prints the MP4
        import hashlib, time, glob
        key = hashlib.md5(b''.join(open(f, 'rb').read() for f in [os.path.join(proj, x) for x in ('project.json', 'scene.js', 'audio/words.json', 'audio/env.json')] if os.path.exists(f))).hexdigest()[:10]
        fd = os.path.join(proj, 'frames', key + ('d' if draft else '')); os.makedirs(fd, exist_ok=True)
        n = int(dur * fps); t0 = time.time(); budget = float(os.environ.get('BUDGET', 250))
        with sync_playwright() as p:
            b, pg = open_page(p, url)
            for i in range(n):
                f = os.path.join(fd, f'{i:05d}.jpg')
                if os.path.exists(f): continue
                if time.time() - t0 > budget: break
                pg.evaluate(f'window.__frame({i / fps})')
                data = base64.b64decode(pg.evaluate(GRAB % (w, h)))
                open(f + '.tmp', 'wb').write(data); os.replace(f + '.tmp', f)
            b.close()
        done = len(glob.glob(fd + '/*.jpg'))
        if done < n: print(f'{done}/{n} frames — run again'); return
        out = os.path.join(proj, f'{name}.mp4'); voice = os.path.join(proj, cfg.get('voice', 'audio/voice.wav'))
        cmd = ['ffmpeg', '-v', 'error', '-y', '-framerate', str(fps), '-i', fd + '/%05d.jpg']
        if os.path.exists(voice): cmd += ['-i', voice, '-c:a', 'aac', '-b:a', '192k']
        subprocess.run(cmd + ['-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], check=True)
        print(out); return
    if os.environ.get('MAX_SECONDS'): dur = min(dur, float(os.environ['MAX_SECONDS']))
    n = int(dur * fps); W = max(1, int(os.environ.get('WORKERS', 4)))
    tmp = tempfile.mkdtemp()
    size = (n + W - 1) // W
    jobs = [(url, list(range(k * size, min(n, (k + 1) * size))), fps, os.path.join(tmp, f'part{k:02d}.mp4'), w, h) for k in range(W)]
    jobs = [j for j in jobs if j[1]]
    print(f'rendering {n} frames ({dur:.1f}s) with {len(jobs)} workers…')
    with Pool(len(jobs)) as pool: parts = pool.map(worker, jobs)
    lst = os.path.join(tmp, 'list.txt'); open(lst, 'w').write(''.join(f"file '{x}'\n" for x in parts))
    silent = os.path.join(tmp, 'video.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', silent], check=True)
    out = os.path.join(proj, f'{name}.mp4')
    voice = os.path.join(proj, cfg.get('voice', 'audio/voice.wav'))
    music = os.path.join(proj, cfg['music']) if cfg.get('music') else None
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', silent]
    if os.path.exists(voice):
        cmd += ['-i', voice]
        if music and os.path.exists(music):
            mv = cfg.get('musicVolume', 0.12)
            cmd += ['-stream_loop', '-1', '-i', music, '-filter_complex',
                    f'[2:a]volume={mv}[m];[m][1:a]sidechaincompress=threshold=0.05:ratio=6[md];[1:a][md]amix=inputs=2:duration=first:normalize=0[a]',
                    '-map', '0:v', '-map', '[a]']
        else:
            cmd += ['-map', '0:v', '-map', '1:a']
        cmd += ['-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest']
    else:
        print('note: no voice file found, rendering silent video'); cmd += ['-c', 'copy']
    subprocess.run(cmd + [out], check=True)
    shutil.rmtree(tmp); print(out)

if __name__ == '__main__': main()
