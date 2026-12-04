"""PROJECT SCENES — NEUTRAL SKELETON (copy to <project>/src/scenes.py).

This file deliberately contains NO topic, NO theme, NO labels. It will refuse to render until you fill in the decisions below,
and every decision must come from the NEW script — not from examples_reference_only/, not from a previous video.

Before editing: write a 6-line visual bible in storyboard.md:
  SUBJECT / MOOD (what is this script about, how should it feel) · SETTING (where, which time of day/light) ·
  CAST (who is on screen; roles come from the script) · PALETTE (semantic colours for THIS topic) ·
  RECURRING METAPHORS (drawn from the script's own imagery) · TRANSITION (shard = energetic, fade = reflective)."""
import sys, os

def _find_kit():
    if os.environ.get('LP_KIT'): return os.environ['LP_KIT']
    d = os.path.dirname(os.path.abspath(__file__))
    for _ in range(8):
        for cand in (os.path.join(d, 'kit'), os.path.join(d, 'lowpoly-2d-motion-graphics', 'kit')):
            if os.path.exists(os.path.join(cand, 'lpkit.py')): return cand
        d = os.path.dirname(d)
    raise RuntimeError('kit/ not found: set LP_KIT=<skill>/kit')
sys.path.insert(0, _find_kit())

from lpkit import *            # Cv, P, use_bg, person, tree, skyline, sun, cloud, waves, thermo, ... (primitives)
from components import *       # heart, balloon, gauge, clock, raincloud, info_card, tank, headline, ... (use only what the script needs)
from patterns import *         # walk_parallax, pair_scene, three_cards, gauge_scene, big_stat, steps_list, bar_chart, cause_chain, split_compare
from themes import apply_theme, define_theme, SKY

# ------------------------------------------------------------------------------------------------------------------
# 1) THEME — REQUIRED, derived from the new script.  Prefer define_theme(); presets are only starting points.
THEME = None
# example:  THEME = define_theme('my_topic', navy='#..', teal='#..', coral='#..', sand='#..', leaf='#..')
# SKY gradients: SKY[...] presets or your own stop lists [(0, hexc('#..')), (1, hexc('#..'))] chosen for this script's light/mood.
# 2) TRANSITION — REQUIRED: 'shard' (energetic/informational) | 'fade' (reflective/emotional) | 'cut'
TRANSITION = None
# 3) CAST — REQUIRED: who appears, taken from the script. hero()/partner()/bystander() give consistent proportions; recolour via kwargs.
# ------------------------------------------------------------------------------------------------------------------

if THEME is None or TRANSITION is None:
    raise SystemExit('scenes_template.py: choose THEME and TRANSITION from the NEW script before rendering (see header).')
apply_theme(THEME)


# ---- bespoke scene skeleton: draw order is background -> far layers -> ground -> objects -> characters -> effects -> label
def scene_example(cv, t, d):                       # t = local seconds, d = scene duration
    use_bg(cv, 'unique_key_1', SKY['noon'], seed=7)  # replace with this script's setting/light
    # ... objects/metaphors that belong to THIS script, with a main motion + ambient motion ...
    # headline(cv, t, 'WORD FROM SCRIPT', 0.3)       # labels only use words from the script


# ---- timeline: (name, start_s, end_s, draw_fn): contiguous from 0, last end >= audio duration
SCENES = [
    # ('S1 ...', 0.00, 4.00, scene_example),
]

CONFIG = dict(transition=TRANSITION, tw0=0.15, tw1=0.40, fps=30)
