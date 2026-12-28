#!/usr/bin/env python3
"""Zero-dependency verification suite for KIGLAND Design System public repository (v1.2.0+)."""
import json, re, shutil, subprocess, sys
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import build_tokens as BT
import build_registry as BR

def rgb(h: str):
    return [int(h[i:i+2], 16) / 255 for i in (1, 3, 5)]

def lum(c):
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

def contrast(a: str, b: str) -> float:
    x, y = sorted([lum(rgb(a)), lum(rgb(b))], reverse=True)
    return (x + 0.05) / (y + 0.05)

def main():
    # 1. Verify src/tokens/ & registry/kigland/ build deterministically with zero drift
    expected = BT.compile_all()
    for path, content in expected.items():
        assert path.exists(), f'Missing compiled artifact: {path.relative_to(ROOT)}'
        assert path.read_text(encoding='utf-8') == content, f'Drift detected in {path.relative_to(ROOT)}; run python3 scripts/build_tokens.py'

    expected_reg = BR.compile_registry()
    for path, content in expected_reg.items():
        assert path.exists(), f'Missing registry artifact: {path.relative_to(ROOT)}'
        assert path.read_text(encoding='utf-8') == content, f'Registry drift in {path.relative_to(ROOT)}; run python3 scripts/build_registry.py'

    reg_root = json.loads((ROOT / 'registry.json').read_text(encoding='utf-8'))
    assert reg_root['name'] == 'kigland' and len(reg_root['items']) >= 10
    for it in reg_root['items']:
        rf = ROOT / 'public/r' / f"{it['name']}.json"
        item_doc = json.loads(rf.read_text(encoding='utf-8'))
        assert item_doc['$schema'] == 'https://ui.shadcn.com/schema/registry-item.json'
        assert item_doc['name'] == it['name'] and item_doc['type'] == it['type']

    # Verify Storybook uses pure graphic icon mark (not wordmark lockup)
    sb_mgr = (ROOT / 'storybook/.storybook/manager.ts').read_text(encoding='utf-8')
    assert 'logo-mark-white.svg' in sb_mgr and 'logo-lockup' not in sb_mgr

    # 2. Validate package.json, schema, Themes Studio manifests, and all compiled token files
    pkg = json.loads((ROOT / 'package.json').read_text(encoding='utf-8'))
    schema = json.loads((ROOT / 'schemas/dtcg.schema.json').read_text(encoding='utf-8'))
    themes_cfg = json.loads((ROOT / 'src/tokens/$themes.json').read_text(encoding='utf-8'))
    meta_cfg = json.loads((ROOT / 'src/tokens/$metadata.json').read_text(encoding='utf-8'))
    assert '$defs' in schema and len(themes_cfg) == 2 and len(meta_cfg['tokenSetOrder']) == 5

    T = json.loads((ROOT / 'tokens/kigland.tokens.json').read_text(encoding='utf-8'))
    dtcg_raw = (ROOT / 'tokens/kigland.dtcg.tokens.json').read_text(encoding='utf-8')
    DTCG = json.loads(dtcg_raw)
    css = (ROOT / 'tokens/kigland.tokens.css').read_text(encoding='utf-8')
    tw = (ROOT / 'tokens/kigland.tailwind.css').read_text(encoding='utf-8')
    shadcn_css = (ROOT / 'tokens/kigland.shadcn.css').read_text(encoding='utf-8')
    mjs = (ROOT / 'tokens/kigland.tokens.mjs').read_text(encoding='utf-8')
    cjs = (ROOT / 'tokens/kigland.tokens.cjs').read_text(encoding='utf-8')
    dts = (ROOT / 'tokens/kigland.tokens.d.ts').read_text(encoding='utf-8')
    pen = json.loads((ROOT / 'tokens/kigland.pen.tokens.json').read_text(encoding='utf-8'))

    assert T['version'] == pkg['version'] == pen['version'], 'Version mismatch across package.json / tokens.json / pen.tokens.json'
    assert 'primitive' in DTCG and 'typography' in DTCG and 'motion' in DTCG
    assert '{primitive.color.magenta.500}' in dtcg_raw, 'DTCG bundle must preserve real primitive aliases'
    assert not re.search(r'[\u4e00-\u9fff]', dtcg_raw), 'DTCG JSON must have pure English descriptions'

    # CSS syntax & completeness checks
    assert css.count('{') == css.count('}'), 'Unbalanced braces in kigland.tokens.css'
    assert tw.count('{') == tw.count('}'), 'Unbalanced braces in kigland.tailwind.css'
    assert shadcn_css.count('{') == shadcn_css.count('}'), 'Unbalanced braces in kigland.shadcn.css'
    assert '{primitive.' not in css and '{primitive.' not in tw and '{primitive.' not in shadcn_css, 'Unresolved DTCG alias leaked into CSS'
    for req_sh in ('--background: var(--kig-bg-canvas);', '--primary: var(--kig-interactive-primary-bg);', '--radius: 0rem;', '@theme inline'):
        assert req_sh in shadcn_css, f'Missing shadcn bridge rule: {req_sh}'
    for req_css in (
        'color-scheme: light;', 'color-scheme: dark;', '@media (prefers-color-scheme: dark)',
        '@media (prefers-reduced-motion: reduce)', '--kig-accent-on-fill:', '--kig-accent-onFill: var(--kig-accent-on-fill);',
        '--kig-interactive-primary-bg-hover:', '--kig-focus-ring:', '--kig-space-6: 128px;',
        '--kig-scrim-dark-bottom:', '--kig-text-body: 17px;', '.kig-tabular', '.kig-focus-ring:focus-visible',
    ):
        assert req_css in css, f'Missing CSS token/rule: {req_css}'
    for req_tw in ('@theme', '--color-kig-primary-hover:', '--color-kig-focus-ring:', '--spacing-kig-6:', '--breakpoint-kig-lg:', '--radius-kig: 0px;'):
        assert req_tw in tw, f'Missing Tailwind token: {req_tw}'
    assert 'export type SemanticColorToken' in dts and 'export const tokens' in mjs and 'module.exports = Object.freeze' in cjs

    # Optional Node syntax & runtime import smoke test when node is installed
    if shutil.which('node'):
        for mod in ('tokens/kigland.tokens.mjs', 'tokens/kigland.tokens.cjs'):
            r = subprocess.run(['node', '--check', str(ROOT / mod)], capture_output=True, text=True)
            assert r.returncode == 0, f'Node syntax check failed for {mod}: {r.stderr}'
        r_esm = subprocess.run(
            ['node', '-e', f"import('{ROOT / 'tokens/kigland.tokens.mjs'}').then(m => {{ if (m.tokens.themes.dark['accent.fill'] !== '#E0106A' || !m.lightTheme['focus.ring']) process.exit(1); }})"],
            capture_output=True, text=True,
        )
        assert r_esm.returncode == 0, f'ESM runtime smoke test failed: {r_esm.stderr}'
        r_cjs = subprocess.run(
            ['node', '-e', f"const t = require('{ROOT / 'tokens/kigland.tokens.cjs'}'); if (t.themes.light['bg.canvas'] !== '#F2F2F4' || !t.darkTheme['interactive.primary.bg-hover']) process.exit(1);"],
            capture_output=True, text=True,
        )
        assert r_cjs.returncode == 0, f'CJS runtime smoke test failed: {r_cjs.stderr}'

    # 3. Verify WCAG AA contrast across core, status, interactive hover/active, borders, and focus rings
    for theme_name, V in T['themes'].items():
        for bg in ('bg.canvas', 'bg.surface'):
            for fg in ('text.primary', 'text.secondary', 'text.muted', 'accent.text'):
                r = contrast(V[fg], V[bg])
                assert r >= 4.5, f'{theme_name} {fg}/{bg} contrast {r:.2f} < 4.5'
            assert contrast(V['focus.ring'], V[bg]) >= 3.0, f'{theme_name} focus.ring/{bg} < 3.0'
        for st in ('state.success', 'state.warning', 'state.error', 'state.info'):
            r = contrast(V[st + '.text'], V[st + '.bg'])
            assert r >= 4.5, f'{theme_name} {st} contrast {r:.2f} < 4.5'
        assert round(contrast(V['accent.onFill'], V['accent.fill']), 2) == 4.72
        assert contrast(V['chart.axis'], V['bg.canvas']) >= 3.0
        assert contrast(V['line.strong'], V['bg.surface']) >= 3.0

        inter = T['interactive'][theme_name]
        for state_bg in ('primary.bg', 'primary.bg-hover', 'primary.bg-active'):
            r = contrast(inter['primary.text'], inter[state_bg])
            assert r >= 4.5, f'{theme_name} interactive {state_bg} contrast {r:.2f} < 4.5'
        for state_bg in ('secondary.bg', 'secondary.bg-hover', 'secondary.bg-active'):
            r = contrast(inter['secondary.text'], inter[state_bg])
            assert r >= 4.5, f'{theme_name} interactive {state_bg} contrast {r:.2f} < 4.5'

    # 4. Verify 18 SVGs, 2 PNGs, deprecated removal, and zero-opacity monochrome compliance
    svgs = sorted((ROOT / 'logos').glob('*.svg'))
    pngs = sorted((ROOT / 'logos').glob('*.png'))
    assert len(svgs) == 18 and len(pngs) == 2
    assert not (ROOT / 'logos/logo-icon-dark.png').exists()

    vb_black = re.search(r'viewBox="([^"]+)"', (ROOT / 'logos/logo-mark-black.svg').read_text()).group(1)
    vb_white = re.search(r'viewBox="([^"]+)"', (ROOT / 'logos/logo-mark-white.svg').read_text()).group(1)
    assert vb_black == vb_white == '0 0 512 466', (vb_black, vb_white)
    assert 'viewBox="0 0 512 512"' in (ROOT / 'logos/favicon.svg').read_text()

    monos = [f for f in svgs if '-mono-' in f.name]
    assert len(monos) == 6
    for mf in monos:
        assert 'opacity' not in mf.read_text(), f'{mf.name} must not contain opacity'
    for lk in ('logo-lockup.svg', 'logo-lockup-dark.svg'):
        txt = (ROOT / 'logos' / lk).read_text()
        assert 'width="848"' in txt and 'height="214"' in txt
    allowed_fills = {'#0B0B0F', '#FFFFFF', '#F2F2F4', '#08080A', 'none'}
    for sf in svgs:
        txt = sf.read_text()
        fills = set(re.findall(r'fill="([^"]+)"', txt))
        assert fills <= allowed_fills, f'{sf.name} unexpected fills: {fills}'
        if '-mono-' not in sf.name:
            ops = set(re.findall(r'(?:fill-)?opacity="([^"]+)"', txt))
            assert ops == {'0.5'}, f'{sf.name} unexpected opacities: {ops}'

    # 5. Verify dist/KIGLAND-logos.zip matches logos/ byte-for-byte
    logo_files = sorted(f for f in (ROOT / 'logos').iterdir() if f.is_file() and not f.name.startswith('.'))
    with ZipFile(ROOT / 'dist/KIGLAND-logos.zip') as zf:
        znames = sorted(zf.namelist())
        expected_zip = sorted(f'logos/{f.name}' for f in logo_files)
        assert znames == expected_zip
        for f in logo_files:
            assert zf.read(f'logos/{f.name}') == f.read_bytes(), f'ZIP mismatch: {f.name}'

    # 6. Cross-document numerical & asset parity across README.md, README.zh-CN.md, and tokens.json
    en_md = (ROOT / 'README.md').read_text(encoding='utf-8')
    zh_md = (ROOT / 'README.zh-CN.md').read_text(encoding='utf-8')
    core_doc_keys = [
        'bg.canvas', 'bg.surface', 'bg.inset', 'text.primary', 'text.secondary', 'text.muted',
        'accent.fill', 'accent.onFill', 'accent.text', 'accent.soft', 'line.subtle',
        'chart.focus', 'chart.primary', 'chart.base', 'chart.grid', 'chart.axis',
        'state.success.text', 'state.success.bg', 'state.warning.text', 'state.warning.bg',
        'state.error.text', 'state.error.bg', 'state.info.text', 'state.info.bg',
    ]
    all_hexes = {T['themes'][th][k] for th in ('dark', 'light') for k in core_doc_keys}
    all_mark_files = [f.name for f in svgs] + [f.name for f in pngs]
    canonical_delivery_nums = ['90 × 54 mm', 'R4.9 mm', '285 × 210 mm', '71.25 mm', '1920 × 1080 px', '1440 × 1440 px', '70–150 dpi']

    for label, md_txt in (('README.md', en_md), ('README.zh-CN.md', zh_md)):
        for hx in all_hexes:
            assert hx in md_txt, f'{label} missing color token {hx}'
        for mf in all_mark_files:
            assert f'logos/{mf}' in md_txt, f'{label} missing mark link logos/{mf}'
        for num in canonical_delivery_nums:
            assert num in md_txt, f'{label} missing canonical delivery measurement {num!r}'
        assert '750 px' not in md_txt
        assert 'logo-icon-dark.png](logos/' not in md_txt

    # 7. Links, zero space URLs, and privacy sanitization across all docs and tokens
    forbidden = ['李明威', 'haiju-yingcai', 'abc74fd3879', '$muted', 'github.com/kigland/kigland-design)', 'github.com/kigland/kigland-design"', 'Gkvnd9NHcoVv96xc7SNcQ2htnye', '内部报告', 'v0.11.0', 'v0.12.0']
    docs = ('README.md', 'README.zh-CN.md', 'logos/README.md', 'llms.txt', 'CHANGELOG.md', 'CONTRIBUTING.md', 'LICENSE')
    for doc_name in docs:
        p = ROOT / doc_name
        assert p.exists() and p.stat().st_size > 100
        txt = p.read_text(encoding='utf-8')
        for bad in forbidden:
            assert bad not in txt, f'Forbidden string {bad!r} in {doc_name}'
        base_dir = p.parent
        for m in re.finditer(r'(?:\]\(|src=")((?:art|logos|tokens|dist|src|schemas)/[^")]+|README(?:\.zh-CN)?\.md|CHANGELOG\.md|CONTRIBUTING\.md|llms\.txt|LICENSE|package\.json)', txt):
            rel = m.group(1)
            assert (base_dir / rel).exists() or (ROOT / rel).exists(), f'Broken link {rel} in {doc_name}'
        for m in re.finditer(r'\]\((https?://[^)]+)\)', txt):
            assert ' ' not in m.group(1), f'Space in URL {m.group(1)!r} in {doc_name}'

    for tf in list((ROOT / 'tokens').iterdir()) + list((ROOT / 'src/tokens').iterdir()):
        if tf.is_file():
            txt = tf.read_text(encoding='utf-8')
            for bad in forbidden:
                assert bad not in txt, f'Forbidden string {bad!r} in {tf.name}'

    # 8. Verify 21 English/Chinese figure pairs
    en_figures = [
        'banner.png', 'colors.png', 'accent.png', 'type.png', 'grid.png', 'marks.png',
        'clearance.png', 'misuse.png', 'cobranding.png', 'crop.png', 'series.png', 'talk.png', 'print.png',
        'dataviz-metrics.png', 'dataviz-icons.png', 'dataviz-dots.png', 'dataviz-composition.png',
        'dataviz-rings.png', 'dataviz-breakdown.png', 'dataviz-trend.png', 'dataviz-range.png',
    ]
    for name in en_figures:
        fp = ROOT / 'art' / 'en' / name
        assert fp.exists() and fp.stat().st_size > 0, f'Missing art/en/{name}'
        assert f'](art/en/{name})' in en_md, f'English README missing art/en/{name}'
        assert f'](art/{name})' not in en_md, f'English README still uses art/{name}'
        assert f'](art/{name})' in zh_md, f'Chinese README missing art/{name}'

    print(
        f'PASS: KIGLAND Design System v{T["version"]} '
        f'(5 DTCG source sets -> 8 compiled artifacts, {len(svgs)} SVGs, {len(pngs)} PNGs, '
        f'{len(en_figures)} EN/ZH figures, WCAG + interactive + zero-drift + parity OK)'
    )

if __name__ == '__main__':
    main()
