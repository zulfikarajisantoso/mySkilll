#!/usr/bin/env python3
"""naskah.py <project> <naskah.txt> — put the user's script into project.json lines (words are never changed)."""
import sys, json, re, os
proj, src = sys.argv[1], sys.argv[2]
p = os.path.join(proj, 'project.json'); cfg = json.load(open(p))
out = []
for para in open(src, encoding='utf-8-sig').read().splitlines():
    for s in re.split(r'(?<=[.!?…])\s+', para.strip()):
        w = s.split()
        while len(w) > 16:  # long sentence: cut at a comma near the middle
            commas = [i + 1 for i, x in enumerate(w[:-1]) if x.endswith(',')]
            k = min(commas, key=lambda i: abs(i - len(w) / 2)) if commas else len(w) // 2
            out.append(' '.join(w[:k])); w = w[k:]
        if w: out.append(' '.join(w))
cfg['lines'] = [{'speaker': 'narator', 'text': t} for t in out]
json.dump(cfg, open(p, 'w'), ensure_ascii=False, indent=2)
for i, t in enumerate(out): print(i, t)
