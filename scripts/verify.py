#!/usr/bin/env python3
"""Zero-dependency verification suite for KIGLAND Design System public repository (v1.1.0+)."""
import json, re
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]

def rgb(h: str):
    return [int(h[i:i+2], 16) / 255 for i in (1, 3, 5)]

def lum(c):
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

def contrast(a: str, b: str) -> float:
    x, y = sorted([lum(rgb(a)), lum(rgb(b))], reverse=True)
    return (x + 0.05) / (y + 0.05)

def main():
    # 1. Validate all 4 token files
    T = json.loads((ROOT / 'tokens/kigland.tokens.json').read_text(encoding='utf-8'))
    dtcg_raw = (ROOT / 'tokens/kigland.dtcg.tokens.json').read_text(encoding='utf-8')
    DTCG = json.loads(dtcg_raw)
    css = (ROOT / 'tokens/kigland.tokens.css').read_text(encoding='utf-8')
    tw = (ROOT / 'tokens/kigland.tailwind.css').read_text(encoding='utf-8')
    assert T['version'] and T['released']
    assert 'primitive' in DTCG and 'color' in DTCG and not re.search(r'[\u4e00-\u9fff]', dtcg_raw), 'DTCG must include primitive layer and pure English descriptions'
    for req_css in ('[data-theme="dark"]', '--kig-space-6: 128px;', '--kig-scrim-dark-bottom:', '--kig-text-body: 17px;', '.kig-tabular'):
        assert req_css in css, f'Missing CSS token: {req_css}'
    for req_tw in ('@theme', '--spacing-kig-6:', '--text-kig-body:', '--tracking-kig-label:', '--radius-kig: 0px;'):
        assert req_tw in tw, f'Missing Tailwind token: {req_tw}'

    # 2. Verify WCAG AA contrast across both themes
    for theme_name, V in T['themes'].items():
        for bg in ('bg.canvas', 'bg.surface'):
            for fg in ('text.primary', 'text.secondary', 'text.muted', 'accent.text'):
                r = contrast(V[fg], V[bg])
                assert r >= 4.5, f'{theme_name} {fg}/{bg} contrast {r:.2f} < 4.5'
        for st in ('state.success', 'state.warning', 'state.error', 'state.info'):
            r = contrast(V[st + '.text'], V[st + '.bg'])
            assert r >= 4.5, f'{theme_name} {st} contrast {r:.2f} < 4.5'
        assert round(contrast(V['accent.onFill'], V['accent.fill']), 2) == 4.72
        assert contrast(V['chart.axis'], V['bg.canvas']) >= 3.0

    # 3. Verify 18 SVGs, 2 PNGs, deprecated removal, and zero-opacity monochrome compliance
    svgs = sorted((ROOT / 'logos').glob('*.svg'))
    pngs = sorted((ROOT / 'logos').glob('*.png'))
    assert len(svgs) == 18, f'Expected 18 SVGs, found {len(svgs)}'
    assert len(pngs) == 2, f'Expected 2 PNGs, found {len(pngs)}'
    assert not (ROOT / 'logos/logo-icon-dark.png').exists(), 'Deprecated logo-icon-dark.png must not exist'

    vb_black = re.search(r'viewBox="([^"]+)"', (ROOT / 'logos/logo-mark-black.svg').read_text()).group(1)
    vb_white = re.search(r'viewBox="([^"]+)"', (ROOT / 'logos/logo-mark-white.svg').read_text()).group(1)
    assert vb_black == vb_white == '0 0 512 466', (vb_black, vb_white)
    assert 'viewBox="0 0 512 512"' in (ROOT / 'logos/favicon.svg').read_text()

    monos = [f for f in svgs if '-mono-' in f.name]
    assert len(monos) == 6, f'Expected 6 mono SVGs, found {len(monos)}'
    for mf in monos:
        assert 'opacity' not in mf.read_text(), f'{mf.name} must not contain opacity'
    for lk in ('logo-lockup.svg', 'logo-lockup-dark.svg'):
        txt = (ROOT / 'logos' / lk).read_text()
        assert 'width="848"' in txt and 'height="214"' in txt, f'{lk} missing explicit dimensions'
    allowed_fills = {'#0B0B0F', '#FFFFFF', '#F2F2F4', '#08080A', 'none'}
    for sf in svgs:
        txt = sf.read_text()
        fills = set(re.findall(r'fill="([^"]+)"', txt))
        assert fills <= allowed_fills, f'{sf.name} unexpected fills: {fills}'
        if '-mono-' not in sf.name:
            ops = set(re.findall(r'(?:fill-)?opacity="([^"]+)"', txt))
            assert ops == {'0.5'}, f'{sf.name} unexpected opacities: {ops}'

    # 4. Verify dist/KIGLAND-logos.zip matches logos/ byte-for-byte
    logo_files = sorted(f for f in (ROOT / 'logos').iterdir() if f.is_file() and not f.name.startswith('.'))
    with ZipFile(ROOT / 'dist/KIGLAND-logos.zip') as zf:
        znames = sorted(zf.namelist())
        expected = sorted(f'logos/{f.name}' for f in logo_files)
        assert znames == expected, (znames, expected)
        for f in logo_files:
            assert zf.read(f'logos/{f.name}') == f.read_bytes(), f'ZIP mismatch: {f.name}'

    # 5. Cross-document numerical & asset parity across README.md, README.zh-CN.md, and tokens.json
    en_md = (ROOT / 'README.md').read_text(encoding='utf-8')
    zh_md = (ROOT / 'README.zh-CN.md').read_text(encoding='utf-8')
    all_hexes = set(T['themes']['dark'].values()) | set(T['themes']['light'].values())
    all_mark_files = [f.name for f in svgs] + [f.name for f in pngs]
    canonical_delivery_nums = ['90 × 54 mm', 'R4.9 mm', '285 × 210 mm', '71.25 mm', '1920 × 1080 px', '1440 × 1440 px', '70–150 dpi']

    for label, md_txt in (('README.md', en_md), ('README.zh-CN.md', zh_md)):
        for hx in all_hexes:
            assert hx in md_txt, f'{label} missing color token {hx}'
        for mf in all_mark_files:
            assert f'logos/{mf}' in md_txt, f'{label} missing mark link logos/{mf}'
        for num in canonical_delivery_nums:
            assert num in md_txt, f'{label} missing canonical delivery measurement {num!r}'
        assert '750 px' not in md_txt, f'{label} contains drifted 750 px measurement'
        assert 'logo-icon-dark.png](logos/' not in md_txt, f'{label} still links deprecated logo-icon-dark.png'

    # 6. Verify all docs exist, have valid links, zero space URLs, and zero internal leaks
    forbidden = ['李明威', 'haiju-yingcai', 'abc74fd3879', '$muted', 'github.com/kigland/kigland-design)', 'github.com/kigland/kigland-design"', 'Gkvnd9NHcoVv96xc7SNcQ2htnye', '内部报告', 'v0.11.0', 'v0.12.0']
    docs = ('README.md', 'README.zh-CN.md', 'logos/README.md', 'llms.txt', 'CHANGELOG.md', 'CONTRIBUTING.md', 'LICENSE')
    for doc_name in docs:
        p = ROOT / doc_name
        assert p.exists() and p.stat().st_size > 100, f'Missing doc: {doc_name}'
        txt = p.read_text(encoding='utf-8')
        for bad in forbidden:
            assert bad not in txt, f'Forbidden string {bad!r} in {doc_name}'
        base_dir = p.parent
        for m in re.finditer(r'(?:\]\(|src=")((?:art|logos|tokens|dist)/[^")]+|README(?:\.zh-CN)?\.md|CHANGELOG\.md|CONTRIBUTING\.md|llms\.txt|LICENSE)', txt):
            rel = m.group(1)
            assert (base_dir / rel).exists() or (ROOT / rel).exists(), f'Broken link {rel} in {doc_name}'
        for m in re.finditer(r'\]\((https?://[^)]+)\)', txt):
            assert ' ' not in m.group(1), f'Space in URL {m.group(1)!r} in {doc_name}'

    for tf in (ROOT / 'tokens').iterdir():
        txt = tf.read_text(encoding='utf-8')
        for bad in forbidden:
            assert bad not in txt, f'Forbidden string {bad!r} in {tf.name}'

    # 7. Verify English-labeled figures in art/en/ for README.md and Chinese figures in art/ for README.zh-CN.md
    en_figures = [
        'banner.png', 'colors.png', 'accent.png', 'type.png', 'grid.png', 'marks.png',
        'clearance.png', 'misuse.png', 'cobranding.png', 'crop.png', 'series.png', 'talk.png', 'print.png',
        'dataviz-metrics.png', 'dataviz-icons.png', 'dataviz-dots.png', 'dataviz-composition.png',
        'dataviz-rings.png', 'dataviz-breakdown.png', 'dataviz-trend.png', 'dataviz-range.png',
    ]
    for name in en_figures:
        fp = ROOT / 'art' / 'en' / name
        assert fp.exists() and fp.stat().st_size > 0, f'Missing English figure art/en/{name}'
        assert f'](art/en/{name})' in en_md, f'English README missing art/en/{name}'
        assert f'](art/{name})' not in en_md, f'English README still uses Chinese figure art/{name}'
        assert f'](art/{name})' in zh_md, f'Chinese README missing art/{name}'

    print(f'PASS: KIGLAND Design System v{T["version"]} ({len(svgs)} SVGs, {len(pngs)} PNGs, {len(logo_files)} zip entries, {len(en_figures)} EN/ZH figures, WCAG + cross-doc parity + links + privacy OK)')

if __name__ == '__main__':
    main()
