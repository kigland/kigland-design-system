#!/usr/bin/env python3
"""Compare compiled W3C DTCG tokens against a base git ref to detect added, changed, and breaking (removed) keys.

Usage:
  python3 scripts/diff_tokens.py [--base <git-ref>] [--fail-on-breaking]
"""
import argparse, json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGET = 'tokens/kigland.dtcg.tokens.json'

def flatten(node: dict, prefix=()) -> dict:
    out = {}
    for k, v in node.items():
        if k.startswith('$'):
            continue
        if isinstance(v, dict) and '$value' in v:
            out['.'.join((*prefix, k))] = (v.get('$type'), v['$value'])
        elif isinstance(v, dict):
            out.update(flatten(v, (*prefix, k)))
    return out

def load_git_ref(ref: str):
    r = subprocess.run(['git', '-C', str(ROOT), 'show', f'{ref}:{TARGET}'], capture_output=True, text=True)
    if r.returncode != 0:
        return None
    return json.loads(r.stdout)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', default='HEAD~1', help='Base git ref to compare against (default: HEAD~1)')
    ap.add_argument('--fail-on-breaking', action='store_true', help='Exit 1 if any existing token key was removed or changed $type')
    args = ap.parse_args()

    base_doc = load_git_ref(args.base)
    curr_doc = json.loads((ROOT / TARGET).read_text(encoding='utf-8'))
    if base_doc is None:
        print(f'INFO: {TARGET} did not exist at base ref {args.base!r}; skipping diff.')
        return

    old = flatten(base_doc)
    new = flatten(curr_doc)

    added = sorted(set(new) - set(old))
    removed = sorted(set(old) - set(new))
    type_changed = sorted(k for k in set(old) & set(new) if old[k][0] != new[k][0])
    val_changed = sorted(k for k in set(old) & set(new) if old[k][0] == new[k][0] and old[k][1] != new[k][1])

    print(f'Token Diff vs {args.base}: +{len(added)} added, ~{len(val_changed)} value-changed, !{len(type_changed)} type-changed, -{len(removed)} removed')
    if removed:
        print('BREAKING (removed keys):')
        for k in removed[:30]:
            print(f'  - {k}')
    if type_changed:
        print('BREAKING (type changed):')
        for k in type_changed[:30]:
            print(f'  ! {k}: {old[k][0]} -> {new[k][0]}')
    if added:
        print(f'Added sample ({len(added)} total):', ', '.join(added[:10]))

    if args.fail_on_breaking and (removed or type_changed):
        print('FAIL: Breaking token changes detected (requires SemVer MAJOR bump).', file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
