#!/usr/bin/env python3
"""Smoke test: python selftest.py [outdir]  -> renders one frame of every pattern + theme and fails loudly on errors."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from lpkit import *
from components import *
from patterns import *
from themes import apply_theme, SKY, THEMES

out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/lp_selftest'
os.makedirs(out, exist_ok=True)
def sub(cv, t): person(cv, 540, 1650, 2.0, ph=t * 5, t=t, **kita())
cases = {
    'walk': walk_parallax(SKY['dawn'], 'st1', tag='DULU', flush_fn=lambda t: min(1, t / 2)),
    'pair': pair_scene(SKY['sunset'], 'st2', tag='DUA ORANG', hearts=True, approach=2.0),
    'cards': three_cards('TIGA PILIHAN', [('SATU', ICONS['heart']), ('DUA', ICONS['tree']), ('TIGA', ICONS['bolt'])], SKY['sunset'], 'st3'),
    'gauge': gauge_scene('METER', SKY['rain'], 'st4', lambda t: min(1, t / 3), 'HARAPAN', subject=sub),
    'stat': big_stat('3X', 'LEBIH CEPAT', SKY['calm_day'], 'st5'),
    'steps': steps_list('LANGKAH', ['SATU', 'DUA', 'TIGA'], SKY['city_day'], 'st6'),
    'bars': bar_chart('GRAFIK', ['A', 'B', 'C'], [0.4, 0.9, 0.65], SKY['nature'], 'st7'),
    'chain': cause_chain('SEBAB AKIBAT', [('POHON', ICONS['tree']), ('PANAS', ICONS['sun']), ('GERAH', ICONS['person'])], SKY['hot'], 'st8'),
    'split': split_compare('BANDING', 'DULU', 'KINI', walk_parallax(SKY['dawn'], 'st9a'), walk_parallax(SKY['hot'], 'st9b', flush_fn=lambda t: 1)),
}
imgs = []
for name, fn in cases.items():
    cv = Cv(); fn(cv, 3.0, 6.0); imgs.append(cv.im); cv2.imwrite(f'{out}/{name}.png', cv.im); print('ok', name)
for th in THEMES:
    apply_theme(th)
    cv = Cv(); three_cards('TEMA ' + th.upper(), [('A', ICONS['heart']), ('B', ICONS['tree']), ('C', ICONS['sun'])], SKY['dusk'], 'th_' + th)(cv, 4.0, 6.0)
    imgs.append(cv.im); print('ok theme', th)
apply_theme('heat_warm')
th_ = [cv2.resize(i, (240, 427)) for i in imgs]
while len(th_) % 7: th_.append(np.zeros_like(th_[0]))
cv2.imwrite(f'{out}/selftest_sheet.png', np.vstack([np.hstack(th_[i:i + 7]) for i in range(0, len(th_), 7)]))
print('SELFTEST PASSED ->', f'{out}/selftest_sheet.png')
