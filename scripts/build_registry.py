#!/usr/bin/env python3
"""Zero-dependency shadcn/ui Registry Compiler for KIGLAND Design System.

Reads layered DTCG sources (src/tokens/) + copy-paste component sources (registry/kigland/)
and deterministically compiles:
  - registry.json               (root catalog conforming to https://ui.shadcn.com/schema/registry.json)
  - public/r/<name>.json        (individual items conforming to https://ui.shadcn.com/schema/registry-item.json)

Usage:
  python3 scripts/build_registry.py          # Compile and write outputs
  python3 scripts/build_registry.py --check  # Fail non-zero if committed registry JSON drifts
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import build_tokens as BT

BASE_URL = 'https://kigland.github.io/kigland-design-system'
AUTHOR = 'KIGLAND Design System <https://github.com/kigland/kigland-design-system>'
ITEM_SCHEMA = 'https://ui.shadcn.com/schema/registry-item.json'
ROOT_SCHEMA = 'https://ui.shadcn.com/schema/registry.json'

def ref(name: str) -> str:
    return f'{BASE_URL}/r/{name}.json'

def build_theme_css_vars() -> tuple[dict, dict]:
    """Derive shadcn cssVars.{theme,light,dark} and css rules directly from src/tokens/."""
    prim = BT.load_json(BT.SRC / 'primitive.tokens.json')
    sem_light = BT.load_json(BT.SRC / 'semantic.light.tokens.json')
    sem_dark = BT.load_json(BT.SRC / 'semantic.dark.tokens.json')
    typo = BT.load_json(BT.SRC / 'typography.tokens.json')
    layout = BT.load_json(BT.SRC / 'layout.tokens.json')

    base_flat = {}
    for tree in (prim, typo, layout):
        for p, tok in BT.walk_tokens(tree):
            base_flat[p] = tok

    def resolve_sem(sem_tree):
        flat = dict(base_flat)
        for p, tok in BT.walk_tokens(sem_tree):
            flat[p] = tok
        r = BT.make_resolver(flat)
        out = {}
        for p, tok in BT.walk_tokens(sem_tree):
            if tok['$type'] == 'gradient' and '$extensions' in tok and 'kigland.css' in tok['$extensions']:
                out[p] = tok['$extensions']['kigland.css']
            else:
                out[p] = r(tok['$value'], (p,))
        return out

    lr = resolve_sem(sem_light)
    dr = resolve_sem(sem_dark)
    sr = BT.make_resolver(base_flat)
    shared = {p: sr(tok['$value'], (p,)) for p, tok in BT.walk_tokens(layout)}
    pres = {p: sr(tok['$value'], (p,)) for p, tok in BT.walk_tokens(prim)}
    tres = {p: sr(tok['$value'], (p,)) for p, tok in BT.walk_tokens(typo)}

    def map_mode(resolved: dict, destructive_hex: str) -> dict:
        v = {
            'background': resolved['color.bg.canvas'],
            'foreground': resolved['color.text.primary'],
            'card': resolved['color.bg.surface'],
            'card-foreground': resolved['color.text.primary'],
            'popover': resolved['color.bg.surface'],
            'popover-foreground': resolved['color.text.primary'],
            'primary': resolved['color.interactive.primary.bg'],
            'primary-foreground': resolved['color.interactive.primary.text'],
            'secondary': resolved['color.interactive.secondary.bg'],
            'secondary-foreground': resolved['color.interactive.secondary.text'],
            'muted': resolved['color.bg.inset'],
            'muted-foreground': resolved['color.text.muted'],
            'accent': resolved['color.accent.soft'],
            'accent-foreground': resolved['color.accent.text'],
            'destructive': destructive_hex,
            'destructive-foreground': '#FFFFFF',
            'border': resolved['color.line.default'],
            'input': resolved['color.line.default'],
            'ring': resolved['color.focus.ring'],
            'radius': '0rem',
            'chart-1': resolved['color.chart.focus'],
            'chart-2': resolved['color.chart.primary'],
            'chart-3': resolved['color.chart.base'],
            'chart-4': resolved['color.state.info.text'],
            'chart-5': resolved['color.state.success.text'],
        }
        # Also inject full --kig-* semantic color variables directly so copy-paste KIGLAND components work immediately
        for k, val in resolved.items():
            if k.startswith('color.'):
                v['kig-' + BT.kebab(k[len('color.'):])] = val
        return v

    light_vars = map_mode(lr, '#9D202A')
    dark_vars = map_mode(dr, '#B91C2B')

    theme_vars = {
        'font-sans': 'var(--kig-font-latin), var(--kig-font-cn)',
        'font-mono': 'var(--kig-font-mono)',
        'radius-sm': '0px',
        'radius-md': '0px',
        'radius-lg': '0px',
        'radius-xl': '0px',
    }

    # Shared non-color variables live in css[":root"] so shadcn does not emit self-referential @theme inline aliases
    css_rules = {
        ':root': {
            '--kig-scrim-dark-bottom': lr['gradient.scrim.dark-bottom'],
            '--kig-scrim-dark-left': lr['gradient.scrim.dark-left'],
            '--kig-font-cn': BT.fmt_font_family(pres['primitive.fontFamily.cn']),
            '--kig-font-latin': BT.fmt_font_family(pres['primitive.fontFamily.latin']),
            '--kig-font-mono': BT.fmt_font_family(pres['primitive.fontFamily.mono']),
            '--kig-tracking-label': pres['primitive.dimension.letterSpacing.label'],
            '--kig-text-h1': tres['typography.web.h1']['fontSize'],
            '--kig-text-h2': tres['typography.web.h2']['fontSize'],
            '--kig-text-body': tres['typography.web.body']['fontSize'],
            '--kig-text-footnote': tres['typography.web.footnote']['fontSize'],
            '--kig-leading-heading': str(tres['typography.web.h1']['lineHeight']),
            '--kig-leading-body': str(tres['typography.web.body']['lineHeight']),
            '--kig-duration-fast': shared['motion.duration.fast'],
            '--kig-duration-normal': shared['motion.duration.normal'],
            '--kig-easing-standard': BT.fmt_bezier(shared['motion.easing.standard']),
        },
        '.kig-tabular': {
            'font-variant-numeric': 'tabular-nums',
        },
        '@media (prefers-reduced-motion: reduce)': {
            ':root': {
                '--kig-duration-fast': '0ms',
                '--kig-duration-normal': '0ms',
            },
        },
    }
    return {'theme': theme_vars, 'light': light_vars, 'dark': dark_vars}, css_rules

def file_entry(rel_path: str, ftype: str) -> dict:
    p = ROOT / rel_path
    assert p.exists(), f'Missing registry source file: {rel_path}'
    return {
        'path': rel_path,
        'type': ftype,
        'content': p.read_text(encoding='utf-8'),
    }

def compile_registry() -> dict:
    css_vars, css_rules = build_theme_css_vars()

    items = [
        {
            'name': 'theme',
            'type': 'registry:theme',
            'title': 'KIGLAND Theme (Light & Dark + WCAG AA Tokens)',
            'description': 'Bridges KIGLAND W3C DTCG tokens into standard shadcn/ui & Tailwind v4 CSS variables (0px sharp geometry, dual WCAG AA themes, Noto Sans SC + Outfit, tabular-nums).',
            'author': AUTHOR,
            'cssVars': css_vars,
            'css': css_rules,
            'docs': 'Toggle dark mode with class="dark" or data-theme="dark" on <html>. Keep brand magenta (#E0106A) <= 8% area and <= 1 focal CTA per view.',
        },
        {
            'name': 'utils',
            'type': 'registry:lib',
            'title': 'cn() Class Name Utility',
            'description': 'Standard clsx + tailwind-merge helper used by KIGLAND UI components.',
            'author': AUTHOR,
            'dependencies': ['clsx', 'tailwind-merge'],
            'files': [file_entry('registry/kigland/lib/utils.ts', 'registry:lib')],
        },
        {
            'name': 'button',
            'type': 'registry:ui',
            'title': 'Button',
            'description': 'Sharp 0px KIGLAND button with WCAG AA magenta primary ramp (#E0106A / #C50D5D / #A50B4D), secondary/outline/ghost/destructive/link variants, and 2px focus-visible ring.',
            'author': AUTHOR,
            'dependencies': ['class-variance-authority'],
            'registryDependencies': [ref('theme'), ref('utils')],
            'files': [file_entry('registry/kigland/ui/button.tsx', 'registry:ui')],
        },
        {
            'name': 'badge',
            'type': 'registry:ui',
            'title': 'Badge',
            'description': 'Paired semantic status & category badge with default 0px sharp corners and optional pill exception for e-commerce product tags.',
            'author': AUTHOR,
            'dependencies': ['class-variance-authority'],
            'registryDependencies': [ref('theme'), ref('utils')],
            'files': [file_entry('registry/kigland/ui/badge.tsx', 'registry:ui')],
        },
        {
            'name': 'card',
            'type': 'registry:ui',
            'title': 'Card',
            'description': 'Sharp 0px content surface with 1px subtle hairline divider and editorial eyebrow/title hierarchy.',
            'author': AUTHOR,
            'registryDependencies': [ref('theme'), ref('utils')],
            'files': [file_entry('registry/kigland/ui/card.tsx', 'registry:ui')],
        },
        {
            'name': 'alert',
            'type': 'registry:ui',
            'title': 'Alert',
            'description': 'WCAG AA semantic status callout pairing tinted surface, high-contrast text, 2px accent bar, and Lucide icon for non-color redundancy.',
            'author': AUTHOR,
            'dependencies': ['class-variance-authority', 'lucide-react'],
            'registryDependencies': [ref('theme'), ref('utils')],
            'files': [file_entry('registry/kigland/ui/alert.tsx', 'registry:ui')],
        },
        {
            'name': 'input',
            'type': 'registry:ui',
            'title': 'Input, Textarea & Label',
            'description': 'Sharp 0px form primitives with default/strong border progression, 2px focus ring, disabled tokens, and aria-invalid error styling.',
            'author': AUTHOR,
            'registryDependencies': [ref('theme'), ref('utils')],
            'files': [file_entry('registry/kigland/ui/input.tsx', 'registry:ui')],
        },
        {
            'name': 'table',
            'type': 'registry:ui',
            'title': 'Data Table',
            'description': 'KIGLAND report table with bg.inset header, left-aligned text, right-aligned tabular-nums TableNumberCell, automatic "—" for missing values, and explicit "0" for zero.',
            'author': AUTHOR,
            'registryDependencies': [ref('theme'), ref('utils')],
            'files': [file_entry('registry/kigland/ui/table.tsx', 'registry:ui')],
        },
        {
            'name': 'metric-card',
            'type': 'registry:ui',
            'title': 'Metric Card',
            'description': 'Editorial KPI card with 0.12em tracked eyebrow, tabular-nums display numeral, and optional single-anchor magenta top rule.',
            'author': AUTHOR,
            'registryDependencies': [ref('theme'), ref('utils')],
            'files': [file_entry('registry/kigland/ui/metric-card.tsx', 'registry:ui')],
        },
        {
            'name': 'scrim-card',
            'type': 'registry:ui',
            'title': 'Scrim Card',
            'description': 'Real photography card enforcing 0px corners and dark gradient scrims (--kig-scrim-dark-bottom/left) so overlaid white text stays >= 4.5:1 without covering faces.',
            'author': AUTHOR,
            'registryDependencies': [ref('theme'), ref('utils')],
            'files': [file_entry('registry/kigland/ui/scrim-card.tsx', 'registry:ui')],
        },
        {
            'name': 'report-layout',
            'type': 'registry:block',
            'title': 'Editorial Report Block',
            'description': 'Drop-in KIGLAND light-theme analytical report starter combining KPI row, status alert, tabular breakdown table, and single magenta primary CTA.',
            'author': AUTHOR,
            'registryDependencies': [
                ref('theme'), ref('button'), ref('badge'), ref('alert'), ref('metric-card'), ref('table'),
            ],
            'files': [file_entry('registry/kigland/blocks/report-layout.tsx', 'registry:block')],
        },
        {
            'name': 'all',
            'type': 'registry:item',
            'title': 'KIGLAND Complete UI Starter',
            'description': 'Installs the KIGLAND theme plus all core UI components (Button, Badge, Card, Alert, Input, Table, MetricCard, ScrimCard) in one command.',
            'author': AUTHOR,
            'registryDependencies': [
                ref('theme'), ref('utils'), ref('button'), ref('badge'), ref('card'),
                ref('alert'), ref('input'), ref('table'), ref('metric-card'), ref('scrim-card'),
            ],
        },
    ]

    # Root registry.json strips inline content from files (per shadcn registry index convention)
    catalog_items = []
    outputs = {}
    for it in items:
        item_payload = {'$schema': ITEM_SCHEMA, **it}
        outputs[ROOT / 'public/r' / f"{it['name']}.json"] = json.dumps(item_payload, ensure_ascii=False, indent=2) + '\n'

        summary = {k: v for k, v in it.items() if k != 'files'}
        if 'files' in it:
            summary['files'] = [{'path': f['path'], 'type': f['type']} for f in it['files']]
        catalog_items.append(summary)

    root_catalog = {
        '$schema': ROOT_SCHEMA,
        'name': 'kigland',
        'homepage': BASE_URL,
        'items': catalog_items,
    }
    outputs[ROOT / 'registry.json'] = json.dumps(root_catalog, ensure_ascii=False, indent=2) + '\n'
    return outputs

def main():
    check_mode = '--check' in sys.argv[1:]
    outputs = compile_registry()
    if check_mode:
        drifted = []
        for path, expected in outputs.items():
            if not path.exists() or path.read_text(encoding='utf-8') != expected:
                drifted.append(str(path.relative_to(ROOT)))
        if drifted:
            print('REGISTRY DRIFT DETECTED: run `python3 scripts/build_registry.py`:', ', '.join(drifted), file=sys.stderr)
            sys.exit(1)
        print(f'REGISTRY CHECK OK: all {len(outputs)} shadcn registry files match sources')
        return

    (ROOT / 'public/r').mkdir(parents=True, exist_ok=True)
    for path, content in outputs.items():
        path.write_text(content, encoding='utf-8')
    print(f'Compiled {len(outputs)} shadcn registry files cleanly (registry.json + public/r/*.json)')

if __name__ == '__main__':
    main()
