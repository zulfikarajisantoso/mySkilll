"""Theme = colours + mood. The STYLE (geometry, faceting, motion, type) is locked; a THEME only swaps colours.

THE PRESETS BELOW ARE STARTING POINTS, NOT TOPIC MAPPINGS. Do not pick one because it exists. Read the new script,
decide its subject/mood/setting/light, then build its own palette with define_theme(...) (preferred) or start from the
closest preset and override colours. 'heat_warm' / 'dusk_emotion' came from two finished videos: never reuse them
just because the new topic is loosely similar, and never reuse those videos' content.

    from themes import apply_theme, SKY
    apply_theme('dusk_emotion')            # mutates lpkit.P in place -> every component re-skins
    use_bg(cv, 'k', SKY['dusk'], seed=3)   # named gradient stop lists

PROVEN themes were shipped in finished videos. DERIVED themes follow the same recipe but were not shipped yet:
check a contact sheet before committing to them."""
from lpkit import P, hexc

# colour overrides applied on top of the base palette (keys are P keys)
THEMES = {
    # EXAMPLE-DERIVED palette ('Urban heat island' video). Warm oranges for heat, teal/green for relief, navy labels.
    'base': dict(),            # untouched base palette
    'heat_warm': dict(),
    # EXAMPLE-DERIVED palette ('expectation / disappointment' video). Dusk violets, rose hearts, slate rain scenes.
    'dusk_emotion': dict(navy=hexc('#2f2a5a'), teal=hexc('#2a9d8f'), coral=hexc('#e5658a')),
    # DERIVED: factual / science / tech explainer, cooler and calmer.
    'fresh_tech': dict(teal=hexc('#1f9bb5'), coral=hexc('#ff7a59'), sand=hexc('#ffd166'), navy=hexc('#16324f'),
                       plum=hexc('#23406b'), rose=hexc('#ff7a59'), leaf=hexc('#3fae8c'), leaf2=hexc('#2d8a6e')),
    # DERIVED: nature / environment / farming.
    'earth_green': dict(teal=hexc('#3b8f6a'), coral=hexc('#d9774a'), sand=hexc('#e8c468'), navy=hexc('#22372b'),
                        plum=hexc('#3d4a35'), rose=hexc('#d9774a'), leaf=hexc('#5fa35a'), leaf2=hexc('#3f7f45')),
    # DERIVED: money / business / productivity.
    'gold_business': dict(teal=hexc('#2a8c82'), coral=hexc('#e0603f'), sand=hexc('#f2c14e'), navy=hexc('#1c2541'),
                          plum=hexc('#3a506b'), rose=hexc('#e0603f')),
}

_BASE = {k: v for k, v in P.items()}


def define_theme(name, **colors):
    """Register a NEW theme for the current script. colors: P keys -> '#rrggbb' (or BGR tuple).
    Semantic keys to consider: navy/plum (labels, night), teal/leaf/mint (calm, nature), coral/orange/sand (energy, warning),
    rose (affection), sky/ice (cool), red (danger), cream (text), skin. Unspecified keys keep the base value."""
    THEMES[name] = {k: (hexc(v) if isinstance(v, str) else v) for k, v in colors.items()}
    return name


def apply_theme(name):
    """Reset P to the base palette, then apply the named theme in place."""
    P.update(_BASE)
    P.update(THEMES[name])
    return name


SKY = {  # (position, colour) stops for use_bg / lowpoly_bg
    'dawn': [(0, hexc('#bfe3f2')), (0.5, hexc('#f6e7cf')), (1, hexc('#d4ead0'))],
    'noon': [(0, hexc('#8ecae6')), (0.5, hexc('#cfe9f5')), (1, hexc('#e9f3dc'))],
    'hot': [(0, hexc('#f4a261')), (0.45, hexc('#f7c77d')), (1, hexc('#e9a35f'))],
    'sunset': [(0, hexc('#5a4a8a')), (0.5, hexc('#e07a9a')), (1, hexc('#ffc9a0'))],
    'dusk': [(0, hexc('#3b3566')), (0.5, hexc('#c4608a')), (1, hexc('#ffb88c'))],
    'night': [(0, hexc('#0f1a38')), (0.6, hexc('#2a2f5a')), (1, hexc('#5a3d5c'))],
    'rain': [(0, hexc('#3e4768')), (0.6, hexc('#6a7596')), (1, hexc('#8b94b0'))],
    'calm_day': [(0, hexc('#a8c8ff')), (0.55, hexc('#e6d0f5')), (1, hexc('#ffd6c4'))],
    'city_day': [(0, hexc('#9fc3e8')), (1, hexc('#dfe6f3'))],
    'nature': [(0, hexc('#d6f0d0')), (0.5, hexc('#a8d5a0')), (1, hexc('#7fb77e'))],
    'indoor_warm': [(0, hexc('#3a2f55')), (1, hexc('#5a3d5c'))],
    'cold': [(0, hexc('#d8f1fb')), (1, hexc('#9fd3ea'))],
    'crisis': [(0, hexc('#f0a35e')), (0.6, hexc('#e76f51')), (1, hexc('#9b3d3d'))],
}
