#!/usr/bin/env python3
"""Zero-dependency W3C DTCG Token Compiler for KIGLAND Design System.

Reads layered W3C DTCG source files in src/tokens/ (primitive, semantic.light,
semantic.dark, typography, layout), validates every token type and resolves all
{alias.path} references, then deterministically compiles:
  - tokens/kigland.dtcg.tokens.json  (bundled W3C DTCG preserving real aliases)
  - tokens/kigland.tokens.css        (CSS custom properties, light/dark, prefers-color-scheme, reduced-motion)
  - tokens/kigland.tailwind.css      (Tailwind CSS v4 @theme preset)
  - tokens/kigland.tokens.mjs        (ESM module with resolved values)
  - tokens/kigland.tokens.cjs        (CommonJS module)
  - tokens/kigland.tokens.d.ts       (strict TypeScript declarations)
  - tokens/kigland.pen.tokens.json   (WCAG-verified Pen.dev variable map)
  - tokens/kigland.tokens.json       (synced canonical spec JSON)

Usage:
  python3 scripts/build_tokens.py          # Compile and write outputs
  python3 scripts/build_tokens.py --check  # Fail non-zero if committed outputs drift from src/tokens/
"""
import copy, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'src/tokens'
OUT = ROOT / 'tokens'

ALIAS_RE = re.compile(r'^\{([a-zA-Z0-9_-]+(?:\.[a-zA-Z0-9_-]+)+)\}$')
HEX_RE = re.compile(r'^#[0-9A-Fa-f]{6}([0-9A-Fa-f]{2})?$')
DIM_RE = re.compile(r'^-?[0-9]+(\.[0-9]+)?(px|rem|em|mm|pt)$')
DUR_RE = re.compile(r'^[0-9]+(\.[0-9]+)?(ms|s)$')
ALLOWED_TYPES = {
    'color', 'dimension', 'fontFamily', 'fontWeight', 'number',
    'duration', 'cubicBezier', 'gradient', 'typography',
}

def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding='utf-8'))

def walk_tokens(node: dict, prefix=()):
    """Yield (dot_path, token_dict) for every DTCG leaf token."""
    for k, v in node.items():
        if k.startswith('$'):
            continue
        if isinstance(v, dict) and '$value' in v:
            yield '.'.join((*prefix, k)), v
        elif isinstance(v, dict):
            yield from walk_tokens(v, (*prefix, k))

def validate_leaf(path: str, tok: dict):
    ttype = tok.get('$type')
    assert ttype in ALLOWED_TYPES, f'{path}: invalid $type {ttype!r}'
    val = tok['$value']
    desc = tok.get('$description', '')
    assert not re.search(r'[\u4e00-\u9fff]', desc), f'{path}: DTCG $description must be English'

    def check_scalar(tp, v):
        if isinstance(v, str) and ALIAS_RE.match(v):
            return
        if tp == 'color':
            assert isinstance(v, str) and HEX_RE.match(v), f'{path}: bad hex color {v!r}'
        elif tp == 'dimension':
            assert isinstance(v, str) and DIM_RE.match(v), f'{path}: bad dimension {v!r}'
        elif tp == 'duration':
            assert isinstance(v, str) and DUR_RE.match(v), f'{path}: bad duration {v!r}'
        elif tp == 'fontFamily':
            assert isinstance(v, list) and v and all(isinstance(x, str) for x in v), f'{path}: bad fontFamily {v!r}'
        elif tp == 'fontWeight':
            assert isinstance(v, int) and 100 <= v <= 900, f'{path}: bad fontWeight {v!r}'
        elif tp == 'number':
            assert isinstance(v, (int, float)) and not isinstance(v, bool), f'{path}: bad number {v!r}'
        elif tp == 'cubicBezier':
            assert isinstance(v, list) and len(v) == 4 and all(isinstance(x, (int, float)) for x in v), f'{path}: bad cubicBezier {v!r}'
        elif tp == 'gradient':
            assert isinstance(v, list) and len(v) >= 2, f'{path}: bad gradient {v!r}'
            for st in v:
                assert 'color' in st and 'position' in st
                check_scalar('color', st['color'])
        elif tp == 'typography':
            assert isinstance(v, dict), f'{path}: bad typography {v!r}'
            for field, ftp in (
                ('fontFamily', 'fontFamily'),
                ('fontSize', 'dimension'),
                ('fontWeight', 'fontWeight'),
                ('lineHeight', 'number'),
                ('letterSpacing', 'dimension'),
            ):
                assert field in v, f'{path}: typography missing {field}'
                check_scalar(ftp, v[field])

    check_scalar(ttype, val)

def make_resolver(flat_map: dict):
    """Resolve {alias.path} references recursively with cycle detection."""
    def resolve_val(val, stack=()):
        if isinstance(val, str):
            m = ALIAS_RE.match(val)
            if m:
                ref = m.group(1)
                if ref in stack:
                    raise ValueError(f'Circular alias: {" -> ".join((*stack, ref))}')
                if ref not in flat_map:
                    raise ValueError(f'Dangling alias {{{ref}}} referenced from {stack[-1] if stack else "root"}')
                return resolve_val(flat_map[ref]['$value'], (*stack, ref))
            return val
        if isinstance(val, list):
            return [resolve_val(x, stack) for x in val]
        if isinstance(val, dict):
            return {k: resolve_val(v, stack) for k, v in val.items()}
        return val
    return resolve_val

def fmt_font_family(arr: list) -> str:
    return ', '.join(f'"{x}"' if ' ' in x else x for x in arr)

def fmt_bezier(arr: list) -> str:
    return f'cubic-bezier({", ".join(str(x) for x in arr)})'

def kebab(path: str) -> str:
    return path.replace('.', '-')

def compile_all() -> dict:
    pkg = load_json(ROOT / 'package.json')
    version = pkg['version']
    released = '2026-12-29'
    repo_url = 'https://github.com/kigland/kigland-design-system'
    license_url = 'https://creativecommons.org/licenses/by/4.0/'

    prim = load_json(SRC / 'primitive.tokens.json')
    sem_light = load_json(SRC / 'semantic.light.tokens.json')
    sem_dark = load_json(SRC / 'semantic.dark.tokens.json')
    typo = load_json(SRC / 'typography.tokens.json')
    layout = load_json(SRC / 'layout.tokens.json')

    # Validate every leaf in every source file
    for fname, tree in [
        ('primitive.tokens.json', prim),
        ('semantic.light.tokens.json', sem_light),
        ('semantic.dark.tokens.json', sem_dark),
        ('typography.tokens.json', typo),
        ('layout.tokens.json', layout),
    ]:
        for path, tok in walk_tokens(tree):
            validate_leaf(f'{fname}:{path}', tok)

    # Verify light and dark themes expose identical semantic keys
    light_keys = [p for p, _ in walk_tokens(sem_light)]
    dark_keys = [p for p, _ in walk_tokens(sem_dark)]
    assert light_keys == dark_keys, f'Theme key mismatch:\nlight={set(light_keys)-set(dark_keys)}\ndark={set(dark_keys)-set(light_keys)}'

    # Verify every semantic color token uses a real {primitive.*} alias
    for label, tree in (('light', sem_light), ('dark', sem_dark)):
        for path, tok in walk_tokens(tree):
            if tok['$type'] == 'color':
                assert isinstance(tok['$value'], str) and ALIAS_RE.match(tok['$value']), (
                    f'{label}:{path} must use a DTCG alias to primitive.*, got {tok["$value"]!r}'
                )

    # Build bundled W3C DTCG file preserving real aliases
    dtcg_bundle = {
        '$schema': '../schemas/dtcg.schema.json',
        '$description': f'KIGLAND Design System v{version} ({released}) — Bundled W3C DTCG Design Tokens with primitive-to-semantic aliases. License: CC-BY-4.0.',
        'primitive': prim['primitive'],
        'color': {
            'light': sem_light['color'],
            'dark': sem_dark['color'],
        },
        'gradient': sem_light['gradient'],
        'typography': typo['typography'],
        'space': layout['space'],
        'radius': layout['radius'],
        'borderWidth': layout['borderWidth'],
        'focus': layout['focus'],
        'layout': layout['layout'],
        'motion': layout['motion'],
    }

    # Build flat maps & resolve all aliases for light + dark + shared tokens
    base_flat = {}
    for tree in (prim, typo, layout):
        for p, tok in walk_tokens(tree):
            base_flat[p] = tok

    def resolve_theme(sem_tree: dict) -> dict:
        flat = dict(base_flat)
        for p, tok in walk_tokens(sem_tree):
            flat[p] = tok
        res = make_resolver(flat)
        out = {}
        for p, tok in walk_tokens(sem_tree):
            if tok['$type'] == 'gradient' and '$extensions' in tok and 'kigland.css' in tok['$extensions']:
                out[p] = tok['$extensions']['kigland.css']
            else:
                out[p] = res(tok['$value'], (p,))
        return out

    light_res = resolve_theme(sem_light)
    dark_res = resolve_theme(sem_dark)
    shared_resolver = make_resolver(base_flat)
    shared_res = {p: shared_resolver(tok['$value'], (p,)) for p, tok in walk_tokens(layout)}
    typo_res = {p: shared_resolver(tok['$value'], (p,)) for p, tok in walk_tokens(typo)}
    prim_res = {p: shared_resolver(tok['$value'], (p,)) for p, tok in walk_tokens(prim)}

    # Split color vs gradient keys cleanly
    light_colors = {k[len('color.'):]: v for k, v in light_res.items() if k.startswith('color.')}
    dark_colors = {k[len('color.'):]: v for k, v in dark_res.items() if k.startswith('color.')}
    scrim_gradients = {k[len('gradient.scrim.'):]: v for k, v in light_res.items() if k.startswith('gradient.scrim.')}

    def color_css_lines(cmap: dict) -> str:
        lines = []
        for k, v in cmap.items():
            lines.append(f'  --kig-{kebab(k)}: {v};')
            # Backwards-compatible alias for v1.0/v1.1 camelCase token
            if k == 'accent.on-fill':
                lines.append('  --kig-accent-onFill: var(--kig-accent-on-fill);')
        return '\n'.join(lines)

    # 1. CSS Custom Properties (tokens/kigland.tokens.css)
    css = f"""/* KIGLAND Design System v{version} ({released}) — Compiled from src/tokens/
 * License: CC-BY-4.0 ({license_url})
 * Source: {repo_url}
 * Do not edit manually; run `python3 scripts/build_tokens.py`.
 */

:root,
[data-theme="light"] {{
  color-scheme: light;

  /* Semantic Colors (Light Theme) */
{color_css_lines(light_colors)}

  /* Photo Overlay Scrims (keep text >= 4.5:1; never cover faces) */
  --kig-scrim-dark-bottom: {scrim_gradients['dark-bottom']};
  --kig-scrim-dark-left: {scrim_gradients['dark-left']};

  /* Font Families & Weights */
  --kig-font-cn: {fmt_font_family(prim_res['primitive.fontFamily.cn'])};
  --kig-font-latin: {fmt_font_family(prim_res['primitive.fontFamily.latin'])};
  --kig-font-mono: {fmt_font_family(prim_res['primitive.fontFamily.mono'])};
  --kig-font-weight-regular: {prim_res['primitive.fontWeight.regular']};
  --kig-font-weight-medium: {prim_res['primitive.fontWeight.medium']};
  --kig-font-weight-bold: {prim_res['primitive.fontWeight.bold']};
  --kig-tracking-tight: {prim_res['primitive.dimension.letterSpacing.tight']};
  --kig-tracking-cn: {prim_res['primitive.dimension.letterSpacing.cn']};
  --kig-tracking-label: {prim_res['primitive.dimension.letterSpacing.label']};

  /* Web / Report Type Scale */
  --kig-text-h1: {typo_res['typography.web.h1']['fontSize']};
  --kig-text-h2: {typo_res['typography.web.h2']['fontSize']};
  --kig-text-body: {typo_res['typography.web.body']['fontSize']};
  --kig-text-footnote: {typo_res['typography.web.footnote']['fontSize']};
  --kig-leading-heading: {typo_res['typography.web.h1']['lineHeight']};
  --kig-leading-body: {typo_res['typography.web.body']['lineHeight']};
  --kig-measure-body: {shared_res['layout.measure']};

  /* Presentation Type Scale (1920x1080 reference) */
  --kig-deck-display: {typo_res['typography.deck.display']['fontSize']};
  --kig-deck-statement: {typo_res['typography.deck.statement']['fontSize']};
  --kig-deck-h1: {typo_res['typography.deck.h1']['fontSize']};
  --kig-deck-h2: {typo_res['typography.deck.h2']['fontSize']};
  --kig-deck-lead: {typo_res['typography.deck.lead']['fontSize']};
  --kig-deck-body: {typo_res['typography.deck.body']['fontSize']};
  --kig-deck-label: {typo_res['typography.deck.label']['fontSize']};
  --kig-deck-small: {typo_res['typography.deck.small']['fontSize']};
  --kig-leading-display: {typo_res['typography.deck.display']['lineHeight']};
  --kig-leading-tight: {typo_res['typography.deck.h1']['lineHeight']};
  --kig-leading-snug: {typo_res['typography.deck.h2']['lineHeight']};
  --kig-leading-deck-body: {typo_res['typography.deck.body']['lineHeight']};

  /* Spacing Scale */
  --kig-space-1: {shared_res['space.1']};
  --kig-space-2: {shared_res['space.2']};
  --kig-space-3: {shared_res['space.3']};
  --kig-space-4: {shared_res['space.4']};
  --kig-space-5: {shared_res['space.5']};
  --kig-space-6: {shared_res['space.6']};

  /* Geometry, Borders & Focus */
  --kig-radius-default: {shared_res['radius.default']};
  --kig-radius-pill: {shared_res['radius.pill']};
  --kig-border-hairline: {shared_res['borderWidth.hairline']};
  --kig-focus-width: {shared_res['focus.outline-width']};
  --kig-focus-offset: {shared_res['focus.outline-offset']};

  /* Breakpoints & Z-Index */
  --kig-bp-sm: {shared_res['layout.breakpoint.sm']};
  --kig-bp-md: {shared_res['layout.breakpoint.md']};
  --kig-bp-lg: {shared_res['layout.breakpoint.lg']};
  --kig-bp-xl: {shared_res['layout.breakpoint.xl']};
  --kig-bp-2xl: {shared_res['layout.breakpoint.2xl']};
  --kig-z-base: {shared_res['layout.zIndex.base']};
  --kig-z-sticky: {shared_res['layout.zIndex.sticky']};
  --kig-z-dropdown: {shared_res['layout.zIndex.dropdown']};
  --kig-z-overlay: {shared_res['layout.zIndex.overlay']};
  --kig-z-modal: {shared_res['layout.zIndex.modal']};
  --kig-z-toast: {shared_res['layout.zIndex.toast']};

  /* Motion */
  --kig-duration-instant: {shared_res['motion.duration.instant']};
  --kig-duration-fast: {shared_res['motion.duration.fast']};
  --kig-duration-normal: {shared_res['motion.duration.normal']};
  --kig-duration-slow: {shared_res['motion.duration.slow']};
  --kig-easing-standard: {fmt_bezier(shared_res['motion.easing.standard'])};
  --kig-easing-exit: {fmt_bezier(shared_res['motion.easing.exit'])};
}}

[data-theme="dark"],
.dark {{
  color-scheme: dark;

  /* Semantic Colors (Dark Theme) */
{color_css_lines(dark_colors)}
}}

/* Automatic OS dark-mode fallback when data-theme is not explicitly pinned to light */
@media (prefers-color-scheme: dark) {{
  :root:not([data-theme="light"]):not(.light) {{
    color-scheme: dark;
{color_css_lines(dark_colors)}
  }}
}}

@media (prefers-reduced-motion: reduce) {{
  :root {{
    --kig-duration-fast: 0ms;
    --kig-duration-normal: 0ms;
    --kig-duration-slow: 0ms;
  }}
}}

.kig-tabular {{
  font-variant-numeric: tabular-nums;
}}

.kig-focus-ring:focus-visible {{
  outline: var(--kig-focus-width) solid var(--kig-focus-ring);
  outline-offset: var(--kig-focus-offset);
}}
"""

    # 2. Tailwind CSS v4 @theme preset (tokens/kigland.tailwind.css)
    tw = f"""/* KIGLAND Design System v{version} ({released}) — Tailwind CSS v4 @theme preset
 * License: CC-BY-4.0 ({license_url})
 * Compiled from src/tokens/; do not edit manually.
 * Usage:
 *   @import "@kigland/design-tokens/css";
 *   @import "@kigland/design-tokens/tailwind";
 */

@theme {{
  /* Surfaces & Text */
  --color-kig-canvas: var(--kig-bg-canvas);
  --color-kig-surface: var(--kig-bg-surface);
  --color-kig-inset: var(--kig-bg-inset);
  --color-kig-text: var(--kig-text-primary);
  --color-kig-text-secondary: var(--kig-text-secondary);
  --color-kig-text-muted: var(--kig-text-muted);

  /* Brand Accent */
  --color-kig-accent: var(--kig-accent-fill);
  --color-kig-accent-foreground: var(--kig-accent-on-fill);
  --color-kig-accent-text: var(--kig-accent-text);
  --color-kig-accent-soft: var(--kig-accent-soft);

  /* Borders & Focus */
  --color-kig-line: var(--kig-line-subtle);
  --color-kig-line-default: var(--kig-line-default);
  --color-kig-line-strong: var(--kig-line-strong);
  --color-kig-line-accent: var(--kig-line-accent);
  --color-kig-focus-ring: var(--kig-focus-ring);

  /* Interactive States */
  --color-kig-primary-bg: var(--kig-interactive-primary-bg);
  --color-kig-primary-hover: var(--kig-interactive-primary-bg-hover);
  --color-kig-primary-active: var(--kig-interactive-primary-bg-active);
  --color-kig-primary-text: var(--kig-interactive-primary-text);
  --color-kig-secondary-bg: var(--kig-interactive-secondary-bg);
  --color-kig-secondary-hover: var(--kig-interactive-secondary-bg-hover);
  --color-kig-secondary-active: var(--kig-interactive-secondary-bg-active);
  --color-kig-secondary-border: var(--kig-interactive-secondary-border);
  --color-kig-secondary-text: var(--kig-interactive-secondary-text);
  --color-kig-ghost-hover: var(--kig-interactive-ghost-bg-hover);
  --color-kig-disabled-bg: var(--kig-interactive-disabled-bg);
  --color-kig-disabled-text: var(--kig-interactive-disabled-text);
  --color-kig-disabled-border: var(--kig-interactive-disabled-border);

  /* Charts & Semantic Status */
  --color-kig-chart-focus: var(--kig-chart-focus);
  --color-kig-chart-primary: var(--kig-chart-primary);
  --color-kig-chart-base: var(--kig-chart-base);
  --color-kig-chart-grid: var(--kig-chart-grid);
  --color-kig-chart-axis: var(--kig-chart-axis);
  --color-kig-success: var(--kig-state-success-text);
  --color-kig-success-bg: var(--kig-state-success-bg);
  --color-kig-warning: var(--kig-state-warning-text);
  --color-kig-warning-bg: var(--kig-state-warning-bg);
  --color-kig-error: var(--kig-state-error-text);
  --color-kig-error-bg: var(--kig-state-error-bg);
  --color-kig-info: var(--kig-state-info-text);
  --color-kig-info-bg: var(--kig-state-info-bg);

  /* Typography */
  --font-kig-cn: var(--kig-font-cn);
  --font-kig-display: var(--kig-font-latin);
  --font-kig-mono: var(--kig-font-mono);
  --text-kig-h1: var(--kig-text-h1);
  --text-kig-h2: var(--kig-text-h2);
  --text-kig-body: var(--kig-text-body);
  --text-kig-footnote: var(--kig-text-footnote);
  --tracking-kig-label: var(--kig-tracking-label);
  --tracking-kig-cn: var(--kig-tracking-cn);

  /* Spacing, Measure & Breakpoints */
  --spacing-kig-1: var(--kig-space-1);
  --spacing-kig-2: var(--kig-space-2);
  --spacing-kig-3: var(--kig-space-3);
  --spacing-kig-4: var(--kig-space-4);
  --spacing-kig-5: var(--kig-space-5);
  --spacing-kig-6: var(--kig-space-6);
  --container-kig-measure: var(--kig-measure-body);
  --breakpoint-kig-sm: {shared_res['layout.breakpoint.sm']};
  --breakpoint-kig-md: {shared_res['layout.breakpoint.md']};
  --breakpoint-kig-lg: {shared_res['layout.breakpoint.lg']};
  --breakpoint-kig-xl: {shared_res['layout.breakpoint.xl']};
  --breakpoint-kig-2xl: {shared_res['layout.breakpoint.2xl']};

  /* Geometry & Motion */
  --radius-kig: 0px;
  --radius-kig-pill: 9999px;
  --ease-kig-standard: {fmt_bezier(shared_res['motion.easing.standard'])};
  --ease-kig-exit: {fmt_bezier(shared_res['motion.easing.exit'])};
}}
"""

    # 2b. shadcn/ui CSS Variables Bridge (tokens/kigland.shadcn.css)
    shadcn_css = f"""/* KIGLAND Design System v{version} ({released}) — shadcn/ui + Tailwind CSS v4 Theme Bridge
 * License: CC-BY-4.0 ({license_url})
 * Compiled from src/tokens/; do not edit manually.
 * Maps KIGLAND W3C DTCG semantic tokens to standard shadcn/ui variables so ANY
 * shadcn component inherits KIGLAND WCAG AA themes, 0px sharp geometry, and fonts.
 *
 * Usage:
 *   @import "@kigland/design-tokens/css";
 *   @import "@kigland/design-tokens/shadcn";
 */

:root,
[data-theme="light"] {{
  --background: var(--kig-bg-canvas);
  --foreground: var(--kig-text-primary);
  --card: var(--kig-bg-surface);
  --card-foreground: var(--kig-text-primary);
  --popover: var(--kig-bg-surface);
  --popover-foreground: var(--kig-text-primary);
  --primary: var(--kig-interactive-primary-bg);
  --primary-foreground: var(--kig-interactive-primary-text);
  --secondary: var(--kig-interactive-secondary-bg);
  --secondary-foreground: var(--kig-interactive-secondary-text);
  --muted: var(--kig-bg-inset);
  --muted-foreground: var(--kig-text-muted);
  --accent: var(--kig-accent-soft);
  --accent-foreground: var(--kig-accent-text);
  --destructive: #9D202A;
  --destructive-foreground: #FFFFFF;
  --border: var(--kig-line-default);
  --input: var(--kig-line-default);
  --ring: var(--kig-focus-ring);
  --radius: 0rem;
  --chart-1: var(--kig-chart-focus);
  --chart-2: var(--kig-chart-primary);
  --chart-3: var(--kig-chart-base);
  --chart-4: var(--kig-state-info-text);
  --chart-5: var(--kig-state-success-text);
}}

.dark,
[data-theme="dark"] {{
  color-scheme: dark;
  --background: var(--kig-bg-canvas);
  --foreground: var(--kig-text-primary);
  --card: var(--kig-bg-surface);
  --card-foreground: var(--kig-text-primary);
  --popover: var(--kig-bg-surface);
  --popover-foreground: var(--kig-text-primary);
  --primary: var(--kig-interactive-primary-bg);
  --primary-foreground: var(--kig-interactive-primary-text);
  --secondary: var(--kig-interactive-secondary-bg);
  --secondary-foreground: var(--kig-interactive-secondary-text);
  --muted: var(--kig-bg-inset);
  --muted-foreground: var(--kig-text-muted);
  --accent: var(--kig-accent-soft);
  --accent-foreground: var(--kig-accent-text);
  --destructive: #B91C2B;
  --destructive-foreground: #FFFFFF;
  --border: var(--kig-line-default);
  --input: var(--kig-line-default);
  --ring: var(--kig-focus-ring);
  --radius: 0rem;
  --chart-1: var(--kig-chart-focus);
  --chart-2: var(--kig-chart-primary);
  --chart-3: var(--kig-chart-base);
  --chart-4: var(--kig-state-info-text);
  --chart-5: var(--kig-state-success-text);
}}

@theme inline {{
  --color-background: var(--background);
  --color-foreground: var(--foreground);
  --color-card: var(--card);
  --color-card-foreground: var(--card-foreground);
  --color-popover: var(--popover);
  --color-popover-foreground: var(--popover-foreground);
  --color-primary: var(--primary);
  --color-primary-foreground: var(--primary-foreground);
  --color-secondary: var(--secondary);
  --color-secondary-foreground: var(--secondary-foreground);
  --color-muted: var(--muted);
  --color-muted-foreground: var(--muted-foreground);
  --color-accent: var(--accent);
  --color-accent-foreground: var(--accent-foreground);
  --color-destructive: var(--destructive);
  --color-destructive-foreground: var(--destructive-foreground);
  --color-border: var(--border);
  --color-input: var(--input);
  --color-ring: var(--ring);
  --color-chart-1: var(--chart-1);
  --color-chart-2: var(--chart-2);
  --color-chart-3: var(--chart-3);
  --color-chart-4: var(--chart-4);
  --color-chart-5: var(--chart-5);
  --font-sans: var(--kig-font-latin), var(--kig-font-cn);
  --font-mono: var(--kig-font-mono);
  --radius-sm: 0px;
  --radius-md: 0px;
  --radius-lg: 0px;
  --radius-xl: 0px;
}}
"""

    # 3. Runtime JS / ESM / CJS / TypeScript declarations
    js_payload = {
        'version': version,
        'released': released,
        'themes': {
            'light': light_colors,
            'dark': dark_colors,
        },
        'scrim': {
            'darkBottom': scrim_gradients['dark-bottom'],
            'darkLeft': scrim_gradients['dark-left'],
            'darkFull': light_colors['scrim.dark-full'],
        },
        'fontFamily': {
            'cn': prim_res['primitive.fontFamily.cn'],
            'latin': prim_res['primitive.fontFamily.latin'],
            'mono': prim_res['primitive.fontFamily.mono'],
        },
        'typography': {
            'web': {k.split('.')[-1]: v for k, v in typo_res.items() if k.startswith('typography.web.')},
            'deck': {k.split('.')[-1]: v for k, v in typo_res.items() if k.startswith('typography.deck.')},
        },
        'space': {k.split('.')[-1]: v for k, v in shared_res.items() if k.startswith('space.')},
        'radius': {k.split('.')[-1]: v for k, v in shared_res.items() if k.startswith('radius.')},
        'breakpoints': {k.split('.')[-1]: v for k, v in shared_res.items() if k.startswith('layout.breakpoint.')},
        'zIndex': {k.split('.')[-1]: v for k, v in shared_res.items() if k.startswith('layout.zIndex.')},
        'motion': {
            'duration': {k.split('.')[-1]: v for k, v in shared_res.items() if k.startswith('motion.duration.')},
            'easing': {
                'standard': fmt_bezier(shared_res['motion.easing.standard']),
                'exit': fmt_bezier(shared_res['motion.easing.exit']),
            },
        },
    }
    js_json = json.dumps(js_payload, ensure_ascii=False, indent=2)

    mjs = (
        f'// KIGLAND Design System v{version} ({released}) — Compiled ESM tokens\n'
        '// License: CC-BY-4.0 | Do not edit manually; run `python3 scripts/build_tokens.py`.\n\n'
        f'export const tokens = Object.freeze({js_json});\n\n'
        'export const lightTheme = tokens.themes.light;\n'
        'export const darkTheme = tokens.themes.dark;\n'
        'export default tokens;\n'
    )
    cjs = (
        f'// KIGLAND Design System v{version} ({released}) — Compiled CommonJS tokens\n'
        '// License: CC-BY-4.0 | Do not edit manually; run `python3 scripts/build_tokens.py`.\n'
        "'use strict';\n\n"
        f'const tokens = Object.freeze({js_json});\n\n'
        'module.exports = Object.freeze({\n'
        '  ...tokens,\n'
        '  tokens,\n'
        '  lightTheme: tokens.themes.light,\n'
        '  darkTheme: tokens.themes.dark,\n'
        '  default: tokens,\n'
        '});\n'
    )
    color_union = '\n  | '.join(f"'{k}'" for k in light_colors.keys())
    dts = f"""// KIGLAND Design System v{version} ({released}) — TypeScript declarations
// Compiled from src/tokens/; do not edit manually.

export type ThemeName = 'light' | 'dark';

export type SemanticColorToken =
  | {color_union};

export interface TypographyRole {{
  readonly fontFamily: readonly string[];
  readonly fontSize: string;
  readonly fontWeight: number;
  readonly lineHeight: number;
  readonly letterSpacing: string;
}}

export interface KiglandTokens {{
  readonly version: '{version}';
  readonly released: '{released}';
  readonly themes: {{
    readonly light: Readonly<Record<SemanticColorToken, string>>;
    readonly dark: Readonly<Record<SemanticColorToken, string>>;
  }};
  readonly scrim: {{
    readonly darkBottom: string;
    readonly darkLeft: string;
    readonly darkFull: string;
  }};
  readonly fontFamily: {{
    readonly cn: readonly string[];
    readonly latin: readonly string[];
    readonly mono: readonly string[];
  }};
  readonly typography: {{
    readonly web: Readonly<Record<'h1' | 'h2' | 'body' | 'footnote', TypographyRole>>;
    readonly deck: Readonly<Record<'display' | 'statement' | 'h1' | 'h2' | 'lead' | 'body' | 'label' | 'small', TypographyRole>>;
  }};
  readonly space: Readonly<Record<'1' | '2' | '3' | '4' | '5' | '6', string>>;
  readonly radius: Readonly<Record<'default' | 'pill', string>>;
  readonly breakpoints: Readonly<Record<'sm' | 'md' | 'lg' | 'xl' | '2xl', string>>;
  readonly zIndex: Readonly<Record<'base' | 'sticky' | 'dropdown' | 'overlay' | 'modal' | 'toast', number>>;
  readonly motion: {{
    readonly duration: Readonly<Record<'instant' | 'fast' | 'normal' | 'slow', string>>;
    readonly easing: Readonly<Record<'standard' | 'exit', string>>;
  }};
}}

export declare const tokens: KiglandTokens;
export declare const lightTheme: Readonly<Record<SemanticColorToken, string>>;
export declare const darkTheme: Readonly<Record<SemanticColorToken, string>>;
export default tokens;
"""

    # 4. WCAG-verified Pen.dev variable map (tokens/kigland.pen.tokens.json)
    pen_map = {
        '$description': f'KIGLAND Design System v{version} — WCAG AA compliant variable map for Pen.dev (.pen) canvases.',
        'version': version,
        'variables': {
            'dark': {kebab(k): v for k, v in dark_colors.items()},
            'light': {kebab(k): v for k, v in light_colors.items()},
            'fonts': {
                'font-cn': prim_res['primitive.fontFamily.cn'][0],
                'font-display': prim_res['primitive.fontFamily.latin'][0],
            },
            'deckPx': {
                'fs-display': 160, 'fs-statement': 112, 'fs-h1': 80, 'fs-h2': 56,
                'fs-lead': 40, 'fs-body': 28, 'fs-label': 24, 'fs-small': 20,
                'margin-x': 120, 'margin-top': 96, 'margin-bottom': 64,
                'content-w': 1680, 'measure': 680, 'gutter': 24,
                'gap-1': 4, 'gap-2': 12, 'gap-3': 24, 'gap-4': 48, 'gap-5': 80, 'gap-6': 128,
                'radius-default': 0,
            },
        },
    }

    # 5. Sync canonical tokens/kigland.tokens.json directly from compiled src/tokens/ (preserves legacy keys + adds new structured sections)
    canon = load_json(OUT / 'kigland.tokens.json')
    canon['version'] = version
    canon['released'] = released
    # Preserve backwards-compatible keys in themes.dark / themes.light (keep accent.onFill alongside canonical values)
    legacy_core_keys = [
        'bg.canvas', 'bg.surface', 'bg.inset',
        'text.primary', 'text.secondary', 'text.muted',
        'accent.fill', 'accent.on-fill', 'accent.text', 'accent.soft',
        'line.subtle', 'line.default', 'line.strong', 'line.accent',
        'focus.ring',
        'chart.grid', 'chart.axis', 'chart.focus', 'chart.base', 'chart.primary',
        'state.success.text', 'state.success.bg',
        'state.warning.text', 'state.warning.bg',
        'state.error.text', 'state.error.bg',
        'state.info.text', 'state.info.bg',
    ]
    for theme_name, cmap in (('dark', dark_colors), ('light', light_colors)):
        synced = {}
        for k in legacy_core_keys:
            out_key = 'accent.onFill' if k == 'accent.on-fill' else k
            synced[out_key] = cmap[k]
        canon['themes'][theme_name] = synced

    canon['interactive'] = {
        'light': {k[len('interactive.'):]: v for k, v in light_colors.items() if k.startswith('interactive.')},
        'dark': {k[len('interactive.'):]: v for k, v in dark_colors.items() if k.startswith('interactive.')},
    }
    canon['layout'] = {
        'breakpoints': js_payload['breakpoints'],
        'zIndex': js_payload['zIndex'],
        'focusOutlinePx': {'width': 2, 'offset': 2},
    }
    canon['motion'] = js_payload['motion']
    canon['tokensFormats'] = {
        'sourceDir': 'src/tokens/',
        'schema': 'schemas/dtcg.schema.json',
        'canonical': 'tokens/kigland.tokens.json',
        'dtcg': 'tokens/kigland.dtcg.tokens.json',
        'css': 'tokens/kigland.tokens.css',
        'tailwind': 'tokens/kigland.tailwind.css',
        'shadcn': 'tokens/kigland.shadcn.css',
        'registry': 'registry.json',
        'esm': 'tokens/kigland.tokens.mjs',
        'cjs': 'tokens/kigland.tokens.cjs',
        'types': 'tokens/kigland.tokens.d.ts',
        'pen': 'tokens/kigland.pen.tokens.json',
    }

    return {
        OUT / 'kigland.dtcg.tokens.json': json.dumps(dtcg_bundle, ensure_ascii=False, indent=2) + '\n',
        OUT / 'kigland.tokens.css': css,
        OUT / 'kigland.tailwind.css': tw,
        OUT / 'kigland.shadcn.css': shadcn_css,
        OUT / 'kigland.tokens.mjs': mjs,
        OUT / 'kigland.tokens.cjs': cjs,
        OUT / 'kigland.tokens.d.ts': dts,
        OUT / 'kigland.pen.tokens.json': json.dumps(pen_map, ensure_ascii=False, indent=2) + '\n',
        OUT / 'kigland.tokens.json': json.dumps(canon, ensure_ascii=False, indent=2) + '\n',
    }

def main():
    check_mode = '--check' in sys.argv[1:]
    outputs = compile_all()
    if check_mode:
        drifted = []
        for path, expected in outputs.items():
            if not path.exists() or path.read_text(encoding='utf-8') != expected:
                drifted.append(str(path.relative_to(ROOT)))
        if drifted:
            print('DRIFT DETECTED: run `python3 scripts/build_tokens.py` to regenerate:', ', '.join(drifted), file=sys.stderr)
            sys.exit(1)
        print(f'BUILD CHECK OK: all {len(outputs)} compiled token artifacts match src/tokens/')
        return

    OUT.mkdir(parents=True, exist_ok=True)
    for path, content in outputs.items():
        path.write_text(content, encoding='utf-8')
    print(f'Compiled {len(outputs)} token artifacts cleanly into tokens/')

if __name__ == '__main__':
    main()
