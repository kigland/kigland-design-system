# Changelog

All notable changes to the **KIGLAND Design System** are documented in this file.

This repository follows **Semantic Versioning (SemVer)**:
- **`PATCH`** (`x.y.Z`): Typo fixes, documentation clarifications, or verification tooling updates with zero token/asset breaking changes.
- **`MINOR`** (`x.Y.0`): Additive tokens, brand marks, diagrams, or new guideline sections that remain backwards-compatible.
- **`MAJOR`** (`X.0.0`): Renaming or removing existing tokens or official brand mark filenames (preceded by a deprecation notice).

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
