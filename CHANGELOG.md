# Changelog

All notable changes to the **KIGLAND Design System** are documented in this file.

This repository follows **Semantic Versioning (SemVer)**:
- **`PATCH`** (`x.y.Z`): Typo fixes, documentation clarifications, or verification tooling updates with zero token/asset breaking changes.
- **`MINOR`** (`x.Y.0`): Additive tokens, brand marks, diagrams, or new guideline sections that remain backwards-compatible.
- **`MAJOR`** (`X.0.0`): Renaming or removing existing tokens or official brand mark filenames (preceded by a deprecation notice).

## [1.3.2] - 2026-12-29

### Changed
- Redrew the Chinese and English covers. The English cover keeps the original split layout, drops the slogan, and uses “Brand visual guidelines” as the title. Both covers add a small magenta kicker and keep a large title. Token values are unchanged.

## [1.3.1] - 2026-12-29

### Changed
- Separated QR guidance from iconography and clarified that QR codes keep dark modules on a solid light background in both themes.
- Rewrote the guidance for eight chart types and shortened the Chinese unit chart title.
- Aligned the cover and live slide photos. Added four examples of common mistakes with title emphasis, gradients, number cards and portrait cropping. The underlying design values are unchanged.

## [1.3.0] - 2026-12-28

### Added
- **shadcn/ui Theme Bridge (`tokens/kigland.shadcn.css`)**: Automatically compiled from `src/tokens/` by `scripts/build_tokens.py`, mapping KIGLAND W3C DTCG tokens to standard shadcn CSS variables (`--background`, `--foreground`, `--card`, `--primary`, `--secondary`, `--muted`, `--accent`, `--destructive`, `--border`, `--ring`, `--radius: 0rem`, `--chart-1..5`) and Tailwind CSS v4 `@theme inline`. Also updated `tokens/kigland.tokens.css` to respond to `.dark` in addition to `[data-theme="dark"]`.
- **Copy-Paste shadcn Component Registry (`registry/kigland/`, `registry.json`, `public/r/*.json`)**: Added zero-dependency `scripts/build_registry.py` (`--check` enforced in CI) compiling 12 static shadcn registry items (`theme`, `utils`, `button`, `badge`, `card`, `alert`, `input`, `table`, `metric-card`, `scrim-card`, `report-layout`, and one-command bundle `all`) conforming to `ui.shadcn.com/schema/registry.json` & `registry-item.json`, verified end-to-end with `npx shadcn@latest add`.
- **Live Interactive Storybook (`storybook/`) & GitHub Pages Deployment (`.github/workflows/pages.yml`)**: Built with Storybook 11 + React 19 + Vite 8 + Tailwind CSS v4 + `@storybook/addon-docs` + `@storybook/addon-a11y` (zero axe-core violations), featuring pure graphic icon mark (`logo-mark-white.svg`), Light/Dark theme toolbar toggle, copy-to-clipboard `npx shadcn@latest add` install bars, and dual hosting of both the Storybook site and `/r/*.json` registry endpoints at `https://kigland.github.io/kigland-design-system/`.

## [1.2.0] - 2026-12-28

### Added
- **Layered W3C DTCG Source Architecture (`src/tokens/`)**: Split design tokens into 5 canonical source sets (`primitive.tokens.json`, `semantic.light.tokens.json`, `semantic.dark.tokens.json`, `typography.tokens.json`, `layout.tokens.json`) plus Figma Tokens Studio manifests (`$themes.json`, `$metadata.json`). Every semantic, typography, and layout token now resolves through real W3C DTCG `{primitive.*}` alias references.
- **Zero-Dependency In-Repo Compiler (`scripts/build_tokens.py`)**: Deterministically compiles `src/tokens/` into 8 artifacts (`kigland.dtcg.tokens.json`, `kigland.tokens.css`, `kigland.tailwind.css`, `kigland.tokens.mjs`, `kigland.tokens.cjs`, `kigland.tokens.d.ts`, `kigland.pen.tokens.json`, and synced `kigland.tokens.json`), with `--check` mode enforced in CI to prevent source-to-output drift.
- **Package & Runtime Exports (`package.json`)**: Added `@kigland/design-tokens` with zero runtime dependencies, subpath exports (`./css`, `./tailwind`, `./dtcg`, `./json`, `./pen`, `./src/*`), ESM/CommonJS runtime bundles, and strict TypeScript declarations (`SemanticColorToken`, `KiglandTokens`).
- **Web Interactive, Border, Layout & Motion Tokens**: Added WCAG AA verified interactive ramps (`interactive.primary/secondary/ghost/disabled` incl. magenta hover `#C50D5D` `5.85:1` and active `#A50B4D` `7.62:1`), border hierarchy (`line.subtle/default/strong/accent`), keyboard focus tokens (`focus.ring`, `focus.outline-width/offset`, `.kig-focus-ring`), composite W3C `$type: "typography"` role tokens, `mono` font family, responsive breakpoints (`sm`–`2xl`), `zIndex` scale, motion durations & `cubicBezier` easings, plus `color-scheme`, `@media (prefers-color-scheme: dark)`, and `@media (prefers-reduced-motion: reduce)` in CSS.
- **Formal Validation & Token Diff Governance**: Added Draft 2020-12 JSON Schema (`schemas/dtcg.schema.json`), automated token diff tool (`scripts/diff_tokens.py` with `--fail-on-breaking`), and Node ESM/CJS runtime smoke tests in `scripts/verify.py` and GitHub Actions.

### Changed / Migration Notes
- **Backwards Compatibility**: `tokens/kigland.tokens.css` (retains `--kig-accent-onFill: var(--kig-accent-on-fill);`), `tokens/kigland.tailwind.css`, and `tokens/kigland.tokens.json` are 100% backwards-compatible with `v1.1.0`.
- **DTCG Bundle Restructuring**: `tokens/kigland.dtcg.tokens.json` migrated from the `v1.1.0` flat type-grouped layout (`dimension.*`, `fontFamily.*`, `fontWeight.*`, `number.*`, `accent.onFill`) to the layered W3C DTCG schema (`primitive.*`, semantic `space.*`, `radius.*`, `borderWidth.*`, `focus.*`, `layout.*`, `motion.*`, composite `typography.*`, and kebab-case `accent.on-fill`).

## [1.1.0] - 2026-12-28

### Added
- **Design Principles**: 4 canonical KIGLAND design principles grounded in official brand canon.
- **Brand Architecture & Co-branding**: Explicit entity boundary matrix (`偶域 KIGLAND`, `KIG.LAND`, `开源人形 OPENDOLL`, `Remi`, licensed IP/partners) and visual geometry diagram (`art/cobranding.png`).
- **Foundations Expansion**: Unified spacing scale (`4 / 12 / 24 / 48 / 80 / 128 px`), photo overlay scrim tokens (`--kig-scrim-dark-bottom`, `--kig-scrim-dark-left`, `--kig-scrim-dark-full`), typographic micro-rules (`tabular-nums`, CJK–Latin spacing, tracking), iconography (`24 px` grid, `1.5–2 px` stroke) and QR code standards (`>= 15 mm`, 4-module quiet zone), and non-colorblind/grayscale accessibility rules.
- **Brand Marks**: 4 new zero-opacity solid monochrome SVGs (`KIGLAND-card-mono-black.svg`, `KIGLAND-fold-mono-white.svg`, `OPENDOLL-mono-black.svg`, `OPENDOLL-mono-white.svg`) and web `favicon.svg` (`512 × 512`), plus upgraded 2-page A4 `KIGLAND-print-test.pdf`.
- **Token Completeness**: Added typography, spacing, measure, and scrim variables to `kigland.tokens.css` and `kigland.tailwind.css`; added primitive color scale and pure English `$description` metadata to `kigland.dtcg.tokens.json`.
- **Adoption & Governance**: Role-based Quick Start, 10-item Pre-Delivery Acceptance Checklist, `llms.txt`, `CHANGELOG.md`, `CONTRIBUTING.md`, and cross-document numerical parity checks in `scripts/verify.py`.

### Fixed
- Aligned English `README.md` Delivery Specifications table programmatically with `tokens/kigland.tokens.json` (5 canonical rows; `1440 px` e-commerce canvas and `sRGB 70–150 dpi` exhibition backdrop).
- Synced `typography.office.fontSources.cn` in `kigland.tokens.json` to `https://github.com/notofonts/noto-cjk/tree/main/Sans`.

### Removed / Deprecated
- Removed legacy dark-brown raster icon `logos/logo-icon-dark.png` (no vector source or palette token). Light product pages now use `logo-mark-black.svg` or `logo-lockup-dark.svg`.

## [1.0.1] - 2026-12-28

### Added
- Switched default GitHub `README.md` to English and moved Simplified Chinese edition to `README.zh-CN.md`.
- Added zero-opacity monochrome icon marks (`logo-mark-mono-black.svg`, `logo-mark-mono-white.svg`) and light-background product lockup (`logo-lockup-dark.svg`).
- Added W3C DTCG (`tokens/kigland.dtcg.tokens.json`) and Tailwind CSS v4 (`tokens/kigland.tailwind.css`) token presets.
- Added automated verification suite (`scripts/verify.py`) and GitHub Actions CI workflow.

### Fixed
- Unified `logo-mark-black.svg` geometry and aspect ratio (`512 × 466`) directly from `logo-mark-white.svg`.
- Rebuilt `logos/KIGLAND-print-test.pdf` from standardized SVGs.
- Fixed the `Noto Sans SC` URL space issue in Feishu and tightened public Feishu comment permissions.

## [1.0.0] - 2026-12-28

### Added
- Initial public release of the KIGLAND Design System (`偶域 KIGLAND`, Suzhou Opendoll Tech Co., Ltd.).
- Published dual-theme WCAG-verified color system, typography, 13 brand marks, 8 chart templates, and print delivery specs.
- Established CC BY 4.0 licensing for documentation/tokens and All Rights Reserved trademark terms, sanitized public design tokens, and cleaned portrait badge privacy details.
