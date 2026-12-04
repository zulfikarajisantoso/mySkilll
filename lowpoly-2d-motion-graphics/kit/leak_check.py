#!/usr/bin/env python3
"""Detect content leaking from the reference examples into a new project.

    python leak_check.py src/scenes.py --script input/script.txt

Flags (1) text labels that also appear in examples_reference_only/ but whose words are not in the new script,
(2) use of example-derived themes.
Exit code 1 if leaks are found. Fix by deriving visuals/labels from the NEW script."""
import argparse, ast, glob, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXAMPLES = os.path.join(HERE, '..', 'examples_reference_only')
STOP = {'dan', 'yang', 'di', 'ke', 'the', 'a', 'of', 'to', 'and', 'in'}


def strings(path):
    out = set()
    try: tree = ast.parse(open(path, encoding='utf-8').read())
    except Exception: return out
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, str):
            v = n.value.strip()
            if 3 <= len(v) <= 60 and re.search(r'[A-Za-z]', v) and ('\n' in v or v == v.upper() or ' ' in v): out.add(v)
    return out


def words(s): return {w for w in re.findall(r"[a-z0-9\-']+", s.lower()) if w not in STOP}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('scenes'); ap.add_argument('--script'); a = ap.parse_args()
    script_words = words(open(a.script, encoding='utf-8').read()) if a.script and os.path.exists(a.script) else set()
    if not script_words: print('WARN: no script given/found; every example label counts as a leak')
    ex = {}
    for f in glob.glob(os.path.join(EXAMPLES, '*', 'scenes.py')):
        for s in strings(f): ex.setdefault(s, os.path.basename(os.path.dirname(f)))
    mine = strings(a.scenes); src = open(a.scenes, encoding='utf-8').read()
    leaks = [(s, ex[s]) for s in sorted(mine) if s in ex and not words(s) <= script_words
             and not re.fullmatch(r'[a-z_0-9]+', s) and not s.startswith(('#', '/'))]
    for s, e in leaks: print(f'LEAK: label {s!r} comes from example "{e}" and its words are not in the new script')
    for th in ('heat_warm', 'dusk_emotion'):
        if re.search(rf"apply_theme\(\s*['\"]{th}['\"]|THEME\s*=\s*['\"]{th}['\"]", src):
            print(f"NOTE: theme '{th}' was derived from an example; use it only if the new script truly calls for exactly that palette. Prefer define_theme().")
    print('LEAK CHECK:', 'FAILED' if leaks else 'passed', f'({len(mine)} labels checked)')
    sys.exit(1 if leaks else 0)


if __name__ == '__main__':
    main()
